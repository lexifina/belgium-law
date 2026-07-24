"""Adds the German text of the Belgian Constitution (verfassung/) to the belgium-law repository, as one commit
appended on main.

    python -X utf8 tools/constitution/verfassung_de.py --repo DIR --src DIR [--commit]

Source: "Die Verfassung Belgiens", edition of July 2026 by the Legal Service of the Chamber of Representatives
(Juristischer Dienst der Abgeordnetenkammer, SJD/2026/0486): the coordinated Constitution of 17 February 1994 with
every revision up to that of 15 July 2026 (Belgisch Staatsblad 24 July 2026). Article 189 of the Constitution makes
its text authentic in Dutch, French and German.
  https://www.dekamer.be/kvvcr/pdf_sections/publications/constitution/2026-0486_-_sjd_verfassung_de_202607_webversie_drukversie.pdf
The PDF is saved to --src (verfassung_de_202607.pdf) and read with pdftotext (poppler, `pdftotext -enc UTF-8 -layout`).

What it does
1. Cuts the text after the table of contents at each article heading ("Artikel 1", "Art. 2", ...); the transitional
   provisions I-VI of Title IX go to disp-trans-01.md ... disp-trans-06.md. File names are those of grondwet/ and
   constitution/. Headings of titles, chapters and sections and page numbers are left out; one paragraph per line;
   words hyphenated at a line end are joined.
2. Checks: every file's text occurs in the PDF text (whitespace and line-end hyphens ignored); the provisions are
   the same as in grondwet/ on main; Article 195 carries the transitional provision of 15 July 2026.
3. Writes verfassung/README.md (edition, source, retrieval date, sha256) and, with --commit, commits verfassung/
   dated noon on 2026-07-24 (in force of the latest revision included), author the revision of 15 July 2026,
   committer Lexifina, dated now.

The edition also prints, in Article 195, the transitional provision of 29 March 2012, which Justel's consolidated
Dutch and French texts no longer carry; the German file keeps the edition's text.
"""
import argparse, datetime as dt, hashlib, os, re, subprocess, sys, urllib.request
from pathlib import Path

URL = ('https://www.dekamer.be/kvvcr/pdf_sections/publications/constitution/'
       '2026-0486_-_sjd_verfassung_de_202607_webversie_drukversie.pdf')
ROM = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6}
AUTHOR = ('L 2026-07-15/04', 'l-2026-07-15-04@ejustice.just.fgov.be.invalid')
COMMITTER = ('Lexifina', 'belgium-law@lexifina.com')


def split(txt):
    lines = txt.split('\n')
    start = next(i for i, l in enumerate(lines) if l.strip() == 'DIE VERFASSUNG')
    arts, cur, paras = {}, None, None
    for l in lines[start:]:
        l = l.replace('\f', '')
        s = l.strip()
        ind = len(l) - len(l.lstrip(' '))
        m = re.fullmatch(r'(?:Artikel|Art\.) (\d+)([a-z]*)', s)
        if m and ind >= 10:
            cur = f'art-{int(m.group(1)):03d}' + (f'-{m.group(2)}' if m.group(2) else '') + '.md'
            paras = arts[cur] = []
            continue
        if not s or re.fullmatch(r'\d+', s):
            continue  # blank lines and page numbers
        if ind >= 10 and (s.isupper() or re.match(r'(TITEL|KAPITEL|ABSCHNITT|UNTERABSCHNITT)\b', s)):
            continue
        if s == s.upper() and re.search(r'[A-ZÄÖÜ]{4}', s) and ind >= 1:
            continue  # heading lines
        mt = re.match(r'(I|II|III|IV|V|VI)\. (.*)', s)
        if mt and ind == 4 and cur is not None and (cur.startswith('art-198') or cur.startswith('disp-')):
            cur = f'disp-trans-{ROM[mt.group(1)]:02d}.md'
            paras = arts.setdefault(cur, [])
            paras.append(mt.group(2))
            continue
        if paras is None:
            continue
        if 4 <= ind <= 7 or not paras or (ind >= 4 and re.match(r'([a-z]\)|\d+[°.]|[–-] )', s)):
            paras.append(s)
        else:
            prev = paras[-1]
            if prev.endswith('-') and not prev.endswith(' -') and re.match(r'[a-zäöüß]', s) \
                    and not re.match(r'(und|oder|bzw)\b', s):
                paras[-1] = prev[:-1] + s
            elif prev.endswith('-') and not prev.endswith(' -') and re.match(r'[A-ZÄÖÜ]', s):
                paras[-1] = prev + s
            else:
                paras[-1] = prev + ' ' + s
    return {k: '\n'.join(v) + '\n' for k, v in arts.items()}


def norm(s):
    return re.sub(r'[\s\-­]', '', s)


def git(repo, *args, inp=None, env=None):
    r = subprocess.run(['git', '-C', str(repo), *args], input=inp, capture_output=True, env=env)
    if r.returncode:
        sys.exit(f'git {args[0]} failed: {r.stderr.decode()[:300]}')
    return r.stdout.decode('utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    pdf = a.src / 'verfassung_de_202607.pdf'
    if not pdf.exists():
        pdf.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL, headers={'User-Agent': 'Mozilla/5.0'})
        pdf.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    sha = hashlib.sha256(pdf.read_bytes()).hexdigest()
    txt = subprocess.run(['pdftotext', '-enc', 'UTF-8', '-layout', str(pdf), '-'], capture_output=True,
                         check=True).stdout.decode('utf-8')
    arts = split(txt)
    body = norm(re.sub(r'(?m)^\s*\d+\s*$', '', txt[txt.index('DIE VERFASSUNG'):]))  # without page numbers
    ok = [f for f, t in arts.items() if all(norm(line) in body for line in t.split('\n') if line)]
    nl = {l.split('/')[-1] for l in git(a.repo, 'ls-tree', '--name-only', 'HEAD', 'grondwet/').split('\n')
          if l.endswith('.md') and not l.endswith('README.md')}
    print(f'{len(ok)}/{len(arts)} match the PDF text; provisions as grondwet/: {set(arts) == nl}')
    if len(ok) != len(arts) or set(arts) != nl:
        sys.exit(f'check failed: {sorted(set(arts) - set(ok))[:5]} {sorted(set(arts) ^ nl)[:5]}')
    if 'Übergangsbestimmung [15. Juli 2026]' not in arts['art-195.md'] or '9. Juni 2024' not in arts['art-195.md']:
        sys.exit('Art. 195 lacks the revision of 15 July 2026')
    today = dt.date.today().isoformat()
    readme = (
        '# Die Verfassung Belgiens (koordinierte Verfassung vom 17. Februar 1994)\n\n'
        'German text of the Belgian Constitution, authentic under Article 189, in the edition of July 2026 by the\n'
        'Legal Service of the Chamber of Representatives (Juristischer Dienst der Abgeordnetenkammer, SJD/2026/0486):\n'
        'the coordinated text of 17 February 1994 with every revision up to that of 15 July 2026 (Belgisch\n'
        'Staatsblad 24 July 2026), in force from 2026-07-24.\n\n'
        f'- Source: <{URL}>\n'
        f'- Retrieved: {today}; sha256 `{sha}`\n'
        f'- {len(arts)} files, named as in `grondwet/` and `constitution/`: one per article, `disp-trans-01.md` ... '
        '`disp-trans-06.md` for the transitional provisions I-VI of Title IX. Headings are not included.\n'
        '- The edition marks repealed provisions "[Aufgehoben]" and also prints, in Article 195, the transitional\n'
        '  provision of 29 March 2012, which the consolidated Dutch and French texts (Justel) no longer carry.\n'
        '- Rebuilt by `tools/constitution/verfassung_de.py`.\n')
    out = {**{f'verfassung/{f}': t for f, t in arts.items()}, 'verfassung/README.md': readme,
           'tools/constitution/verfassung_de.py': Path(__file__).read_text(encoding='utf-8')}
    if not a.commit:
        print(arts['art-001.md'], arts['disp-trans-03.md'])
        return
    env = {**os.environ, 'GIT_INDEX_FILE': str(a.src.resolve() / 'verfassung.index'), 'GIT_NO_LAZY_FETCH': '1'}
    parent = git(a.repo, 'rev-parse', 'HEAD').strip()
    git(a.repo, 'read-tree', parent, env=env)
    for p, t in out.items():
        oid = git(a.repo, 'hash-object', '-w', '--stdin', inp=t.encode('utf-8')).strip()
        git(a.repo, 'update-index', '--add', '--cacheinfo', f'100644,{oid},{p}', env=env)
    tree = git(a.repo, 'write-tree', '--missing-ok', env=env).strip()
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+0000')
    cenv = {**env, 'GIT_AUTHOR_NAME': AUTHOR[0], 'GIT_AUTHOR_EMAIL': AUTHOR[1],
            'GIT_AUTHOR_DATE': '2026-07-24T12:00:00+0200', 'GIT_COMMITTER_NAME': COMMITTER[0],
            'GIT_COMMITTER_EMAIL': COMMITTER[1], 'GIT_COMMITTER_DATE': now}
    msg = ('Verfassung: German text, version in force from 2026-07-24\n\n'
           'Die Verfassung Belgiens (koordinierte Verfassung vom 17. Februar 1994), German text, with every\n'
           'revision up to that of 15 July 2026 (Belgisch Staatsblad 24 July 2026). Official text from the\n'
           'edition of July 2026 by the Legal Service of the Chamber of Representatives (SJD/2026/0486),\n'
           f'retrieved {today}, sha256 {sha}.\n\n'
           f'{len(arts)} provisions; each file checked against the edition\'s text ({len(ok)}/{len(arts)} match).\n\n'
           'Law: L 2026-07-15/04\nKind: constitution\nIn-force: 2026-07-24\n'
           f'Source: {URL}\n')
    c = git(a.repo, '-c', f'user.name={COMMITTER[0]}', '-c', f'user.email={COMMITTER[1]}', 'commit-tree', tree,
            '-p', parent, inp=msg.encode('utf-8'), env=cenv).strip()
    git(a.repo, 'update-ref', 'refs/heads/main', c)
    print('HEAD', c)


if __name__ == '__main__':
    main()
