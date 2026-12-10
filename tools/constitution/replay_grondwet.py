"""Replays the Dutch text of the Belgian Constitution (grondwet/) in the belgium-law repository, from the coordinated
text of 17 February 1994 to the present: one commit per version, oldest first, appended on top of main.

    python -X utf8 tools/constitution/replay_grondwet.py --repo DIR --src DIR [--commit]

Without --commit it only builds and checks the versions and prints what it would commit.

Sources (official, Justel / SPF Justice), saved to --src when missing:
  - the consolidated Grondwet: https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&lg_txt=n&cn_search=1994021730
    (justel_gw_nl.html);
  - its 79 archived versions (nl/archNNN.html), https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&arch=NNN
    &lg_txt=nl&type=&sort=&numac_search=1994021048&cn_search=1994021730&caller=eli&&view_numac=1994021730nl .
    Archived versions 001-026 hold the wording that an amendment replaced (the articles concerned only); 027-079 hold
    the whole text before each later amendment.

How the versions are built
1. The repository's grondwet/ history starts on 2008-12-02 (the oldest consolidated text Justel publishes). That
   version (with Art. 1, which a correction commit restored) is the end point of the reconstruction.
2. Before it: for each article, the wordings in archived versions 001-026, in order, followed by its 2008 wording.
   An article takes its next wording on the day the amending revision came into force; articles inserted by a
   revision (Justel note "Ingevoegd bij W ...") are absent before that day. The coordinated text of 1994 is the first
   wording of every article that is not an insertion.
3. In-force days: the coordinated text 1994-02-27 (Justel: Inwerkingtreding 27 februari 1994). Revisions up to 2008:
   the day given by the Inwerkingtreding notes of Justel's current consolidated text, which for every revision of
   that period is the day of publication in the Belgisch Staatsblad (older archived pages print publication + 10
   days; the current notes supersede them). Revisions whose notes no longer appear in the current text are dated on
   their publication day in the same way. The 2002 revision of Art. 157 is one version on 2003-01-31: the new first
   paragraph and its transitional provision were inserted that day (the first paragraph applies from the repeal of
   the law of 15 June 1899, which its own transitional provision states).
4. From 2008-12-02 on, the versions are the repository's own versions (same days, same authors), with Art. 1 present.
5. Article files use the repository's form: amendment notes and markers removed, one paragraph per line.

Checks (the script stops before committing if one fails)
  - the parser reproduces every article file of grondwet/ on main from the current Justel page;
  - the last replayed version equals grondwet/ on main;
  - every pre-2008 revision changes the same articles on the same day as the French text's history (constitution/),
    except where listed in KNOWN_FR_DIFF;
  - the 1994 version has as many articles as the French 1994 version.

Commits: author = the revision (L YYYY-MM-DD/NN <l-...@ejustice.just.fgov.be.invalid>) or the coordinated text, dated
noon Europe/Brussels on the in-force day; committer Lexifina, dated now.
"""
import argparse, datetime as dt, hashlib, html, os, re, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

CUR_URL = 'https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&lg_txt=n&cn_search=1994021730'
ARCH_URL = ('https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&arch={n:03d}&lg_txt=nl&type=&sort='
            '&numac_search=1994021048&cn_search=1994021730&caller=eli&&view_numac=1994021730nl')
LAW_URL = 'https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&lg_txt=n&cn_search={}'
GW_AUTHOR = ('Gecoördineerde Grondwet 1994', 'grondwet-1994@ejustice.just.fgov.be.invalid')
COMMITTER = ('Lexifina', 'belgium-law@lexifina.com')
# The French history credits Art. 140 to no law (2008-12-29); Justel's archived version 018 shows it was changed by
# the revision of 25 February 2005 (in force 2005-03-11). The French history dates Art. 115 and transitional
# provisions IV and V on 2005-03-21; the current Justel notes give 2005-03-11 for the revision of 25 February 2005.
KNOWN_FR_DIFF = {('2005-03-11', 'art-140.md'), ('2005-03-11', 'art-115.md'), ('2005-03-11', 'disp-trans-04.md'),
                 ('2005-03-11', 'disp-trans-05.md'), ('2005-03-21', 'art-115.md'),
                 ('2005-03-21', 'disp-trans-04.md'), ('2005-03-21', 'disp-trans-05.md')}
ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6}


def fetch(url, path: Path):
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        path.write_bytes(urllib.request.urlopen(req, timeout=120).read())
        time.sleep(1)
    return path.read_bytes()


def fname(a):
    if a in ROMAN:
        return f'disp-trans-{ROMAN[a]:02d}.md'
    m = re.fullmatch(r'(\d+)([a-z]*)', a, re.I)
    if not m:
        return None  # headings (M, M1, ...) and annexes (N1, N2)
    return f'art-{int(m.group(1)):03d}' + (f'-{m.group(2).lower()}' if m.group(2) else '') + '.md'


def _segments(s):
    marks = list(re.finditer(r"NAME='Art\.([^']+)'", s))
    for k, m in enumerate(marks):
        end = s.rfind('<', 0, marks[k + 1].start()) if k + 1 < len(marks) else len(s)
        t = s[m.start():end]
        for cut in ('Wijziging(en)', '----------', 'Parlementaire werkzaamheden'):
            t = t.split(cut)[0]
        yield m.group(1), t


def articles(raw):
    """{file name: text} in the repository's form."""
    s = raw.decode('cp1252')
    s = re.sub(r'\[\s*<sup>.*?</sup>\s*', '', s, flags=re.S)
    s = re.sub(r'\s*\]\s*<sup>.*?</sup>', '', s, flags=re.S)
    out = {}
    for a, t in _segments(s):
        t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
        t = re.sub(r'&lt;', '&lt;', t, flags=re.I)
        t = re.sub(r'&gt;', '&gt;', t, flags=re.I)
        repealed = re.search(r'&lt;\s*Opgeheven', t)
        t = re.sub(r'&lt;(?:(?!&gt;).)*&gt;', ' ', t, flags=re.S)
        t = re.sub(r'\(ingevoegd\s+bij\s[^()]*?Inwerkingtreding[^()]*?\)', ' ', t, flags=re.S | re.I)
        t = html.unescape(re.sub(r'<[^>]*>', '', t.split('>', 1)[1]))
        t = re.sub(r'^\s*(Art\.|Artikel)\s+\S+?\s*\.\s*', '', t)
        lines = [re.sub(r'\s+([:;])', r'\1', re.sub(r'\s+', ' ', x)).strip() for x in t.split('\n')]
        lines = [re.sub(r'(\S) \.$', r'\1.', re.sub(r'\.\.\. \.', '....', x)) for x in lines]
        lines = [x for x in lines if x and x != '...']
        if not lines and repealed:
            lines = ['(Opgeheven)']
        while lines and re.match(r'(TITEL|HOOFDSTUK|AFDELING|ONDERAFDELING|BIJLAGEN)\b', lines[-1], re.I):
            lines.pop()
        f = fname(a)
        if f:
            out[f] = '\n'.join(lines) + '\n'
    return out


def notes(raw):
    """{file name: [(kind, law id, in-force day ISO)]} from Justel's amendment notes."""
    s = raw.decode('cp1252')
    out = {}
    for a, t in _segments(s):
        t = re.sub(r"<a [^>]*title='([^']*)'", lambda x: ' ' + x.group(1).replace('<', '&lt;').replace('>', '&gt;') + ' ',
                   t, flags=re.I)
        t = re.sub(r'\s+', ' ', html.unescape(html.unescape(re.sub(r'<[^>]*>', '', t))))
        f = fname(a)
        if not f:
            continue
        res = []
        for kind, law, d in re.findall(r'(Ingevoegd bij|Opgeheven bij)?\s*W\s*(\d{4}-\d\d-\d\d/\d+)[^;>)]*?;?\s*'
                                       r'Inwerkingtreding\s*:\s*(\d\d-\d\d-\d{4}|\d{4}-\d\d-\d\d)', t, flags=re.I):
            iso = d if d[4] == '-' else f'{d[6:]}-{d[3:5]}-{d[:2]}'
            res.append(((kind or 'W').split()[0].lower(), law, iso))
        # an insertion note belongs to the article only when it opens the article (not a heading after it)
        head = re.match(r"[^>]*>\s*Art\.\s*\S+?\s*\.\s*[<(]\s*Ingevoegd", t, flags=re.I)
        res = [r for r in res if r[0] != 'ingevoegd' or head]
        out[f] = res
    return out


def archive_index(raw):
    """[(law date, publication date)] of the newest archive's list, by archive number."""
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', raw.decode('cp1252'))))
    t = t.split('Wijziging(en)', 1)[1]
    rows = re.findall(r'Gewijzigd door WET van (\d\d-\d\d-\d{4}) gepubl\. op (\d\d-\d\d-\d{4})', t)
    iso = lambda d: f'{d[6:]}-{d[3:5]}-{d[:2]}'
    return {79 - i: (iso(a), iso(b)) for i, (a, b) in enumerate(rows)}


def git(repo, *args, inp=None, env=None, raw=False):
    r = subprocess.run(['git', '-C', str(repo), *args], input=inp, capture_output=True, env=env)
    if r.returncode:
        sys.exit(f'git {args[0]} failed: {r.stderr.decode()[:300]}')
    return r.stdout if raw else r.stdout.decode('utf-8')


def tree_files(repo, rev):
    ents = [l.split('\t') for l in git(repo, 'ls-tree', rev, 'grondwet/').splitlines()]
    ents = [(p.split('/')[-1], meta.split()[2]) for meta, p in ents
            if p.endswith('.md') and not p.endswith('README.md')]
    out = git(repo, 'cat-file', '--batch', inp=('\n'.join(o for _, o in ents) + '\n').encode(), raw=True,
              env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'})
    res, pos = {}, 0
    for name, _ in ents:
        nl = out.index(b'\n', pos)
        size = int(out[pos:nl].split()[2])
        res[name] = out[nl + 1:nl + 1 + size].decode('utf-8')
        pos = nl + 2 + size
    return res


def brussels_tz(day):
    d = dt.date.fromisoformat(day)
    last_sun = lambda y, m: max(dt.date(y, m, k) for k in range(22, 32 if m in (3, 10) else 31)
                                if dt.date(y, m, k).weekday() == 6)
    start, end = last_sun(d.year, 3), last_sun(d.year, 10 if d.year >= 1996 else 9)
    return '+0200' if start <= d < end else '+0100'


def label(files):
    def one(f):
        if f.startswith('disp-trans-'):
            return 'Overgangsbepaling ' + {v: k for k, v in ROMAN.items()}[int(f[11:13])]
        m = re.match(r'art-(\d+)(?:-(\w+))?\.md', f)
        return f'Art. {int(m.group(1))}{m.group(2) or ""}'
    fs = sorted(files)
    return ', '.join(one(f) for f in fs) if len(fs) <= 3 else f'{len(fs)} provisions'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    repo, src = a.repo, a.src
    cur_raw = fetch(CUR_URL, src / 'justel_gw_nl.html')
    arch_raw = {n: fetch(ARCH_URL.format(n=n), src / 'nl' / f'arch{n:03d}.html') for n in range(1, 80)}
    sha = {n: hashlib.sha256(b).hexdigest() for n, b in arch_raw.items()}
    sha_cur = hashlib.sha256(cur_raw).hexdigest()
    idx = archive_index(arch_raw[79])
    assert len(idx) == 79, len(idx)

    main_files = tree_files(repo, 'origin/main')
    cur = articles(cur_raw)
    bad = [f for f in main_files if cur.get(f) != main_files[f]]
    print(f'parser vs main: {len(main_files) - len(bad)}/{len(main_files)} match')
    if bad or set(cur) != set(main_files):
        sys.exit(f'parser check failed: {bad[:5]}')

    # repository versions from 2008-12-02 on
    log = [l.split('\x1f') for l in git(repo, 'log', '--reverse', '--format=%H\x1f%ad\x1f%an\x1f%ae\x1f%s\x1f%B\x1e',
                                         '--date=raw', 'origin/main', '--', 'grondwet').split('\x1e') if l.strip()]
    log = [[x.strip('\n') for x in r] for r in log]
    versions = []  # (commit, unix+tz, author, email, subject, body)
    for h, ad, an, ae, s, b in log:
        if s.startswith('Correction') or an == 'Lexifina':
            continue
        versions.append((h, ad, an, ae, s, b))
    assert 'oldest version available' in versions[0][4]
    base = tree_files(repo, versions[0][0])
    base.setdefault('art-001.md', main_files['art-001.md'])  # the repository's correction of Art. 1

    # notes from every source: (file, law date) -> law ids; insertions
    all_notes = [notes(cur_raw)] + [notes(arch_raw[n]) for n in range(1, 80)]
    law_ids, inserted = {}, {}
    for ns in all_notes:
        for f, lst in ns.items():
            for kind, law, d in lst:
                law_ids.setdefault((f, law[:10]), set()).add(law)
    for f, lst in notes(cur_raw).items():
        for kind, law, d in lst:
            if kind == 'ingevoegd' and d < '2008-12-02':
                inserted[f] = (law, d)
    cur_dates = {}
    for f, lst in notes(cur_raw).items():
        for kind, law, d in lst:
            cur_dates.setdefault(law, set()).add(d)

    # per-article chains before 2008-12-02
    arch = {n: articles(arch_raw[n]) for n in range(1, 27)}
    events = {}  # (day, law) -> {file: text}
    for n in range(1, 27):
        lawdate, pub = idx[n]
        for f, old in arch[n].items():
            nxt = next((arch[k][f] for k in range(n + 1, 27) if f in arch[k]), base[f])
            if nxt == old:
                continue
            laws = law_ids.get((f, lawdate), set())
            if len(laws) != 1:
                sys.exit(f'archive {n:03d} {f}: law not identified ({laws})')
            law = laws.pop()
            day = pub
            if cur_dates.get(law) and pub not in cur_dates[law]:
                print(f'  note: {law} current notes {sorted(cur_dates[law])}, dated on publication {pub}')
            events.setdefault((day, law), {})[f] = nxt
    first = {}
    for f in base:
        chain = [arch[n][f] for n in range(1, 27) if f in arch[n]]
        first[f] = chain[0] if chain else base[f]
    for f, (law, day) in inserted.items():
        events.setdefault((day, law), {})[f] = first[f]
    v1994 = {f: t for f, t in first.items() if f not in inserted}

    # check against the French history before 2008-12-02
    fr = {}
    for line in git(repo, 'log', '--format=@%ad', '--date=short', '--name-only', '--until=2008-12-01',
                    'origin/main', '--', 'constitution').splitlines():
        if line.startswith('@'):
            d = line[1:]
        elif line.strip().endswith('.md') and not line.endswith('README.md') and d > '1994-02-27':
            fr.setdefault(d, set()).add(line.split('/')[-1])
    nl = {}
    for (day, law), fs in events.items():
        nl.setdefault(day, set()).update(fs)
    fr_pairs = {(d, f) for d, fs in fr.items() for f in fs}
    nl_pairs = {(d, f) for d, fs in nl.items() for f in fs}
    diff = (fr_pairs ^ nl_pairs) - KNOWN_FR_DIFF
    print(f'pre-2008 changes vs French history: {len(nl_pairs)} article changes, unexplained differences {sorted(diff)}')
    if diff:
        sys.exit('French history check failed')
    fr94 = [l for l in git(repo, 'ls-tree', '--name-only', 'ca46df5630', 'constitution/').splitlines()
            if l.endswith('.md') and not l.endswith('README.md')]
    print(f'1994 version: {len(v1994)} provisions (French 1994 version: {len(fr94)})')
    if len(v1994) != len(fr94):
        sys.exit('1994 count check failed')

    # the sequence of versions
    seq = [('1994-02-27', None, v1994)]
    state = dict(v1994)
    for (day, law) in sorted(events):
        state = {**state, **events[(day, law)]}
        seq.append((day, law, dict(state)))
    if state != base:
        sys.exit('reconstruction does not end on the 2008-12-02 version')
    later = []
    prev = base
    for h, ad, an, ae, s, b in versions[1:]:
        st = tree_files(repo, h)
        st.setdefault('art-001.md', main_files['art-001.md'])
        if st != prev:
            later.append((h, ad, an, ae, s, b, st))
        prev = st
    if prev != main_files:
        sys.exit('last version differs from main')
    print(f'versions: 1 (1994) + {len(seq) - 1} (1994-2008) + {len(later)} (2008-2026); last equals main: yes')

    # commits
    if not a.commit:
        for day, law, st in seq:
            print(day, law or 'coordinated text', label([f for f in st]) if law is None else '')
        return
    env0 = {**os.environ, 'GIT_COMMITTER_NAME': COMMITTER[0], 'GIT_COMMITTER_EMAIL': COMMITTER[1]}
    idxfile = Path(tempfile.mkdtemp()) / 'index'
    env0['GIT_INDEX_FILE'] = str(idxfile)
    parent = git(repo, 'rev-parse', 'HEAD').strip()
    git(repo, 'read-tree', parent, env=env0)
    current = tree_files(repo, parent)

    def commit(files, author, authordate, message):
        nonlocal parent, current
        for f in sorted(set(current) - set(files)):
            git(repo, 'update-index', '--force-remove', f'grondwet/{f}', env=env0)
        for f, t in files.items():
            if current.get(f) != t:
                oid = git(repo, 'hash-object', '-w', '--stdin', inp=t.encode('utf-8')).strip()
                git(repo, 'update-index', '--add', '--cacheinfo', f'100644,{oid},grondwet/{f}', env=env0)
        tree = git(repo, 'write-tree', '--missing-ok', env=env0).strip()
        now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+0000')
        env = {**env0, 'GIT_AUTHOR_NAME': author[0], 'GIT_AUTHOR_EMAIL': author[1], 'GIT_AUTHOR_DATE': authordate,
               'GIT_COMMITTER_DATE': now}
        parent = git(repo, '-c', f'user.name={COMMITTER[0]}', '-c', f'user.email={COMMITTER[1]}', 'commit-tree',
                     tree, '-p', parent, inp=message.encode('utf-8'), env=env).strip()
        current = dict(files)

    intro = ('Part of a replay of the Dutch text (grondwet/) from the coordinated text of 1994 to the present, one\n'
             'commit per version, oldest first.')
    day, _, st = seq[0]
    commit(st, GW_AUTHOR, f'{day}T12:00:00{brussels_tz(day)}',
           f'Gw.: coordinated text of 17 February 1994 (replay of the Dutch text from 1994)\n\n'
           f'De gecoördineerde Grondwet (17 februari 1994) as coordinated, in force from 1994-02-27.\n{intro}\n\n'
           f'Rebuilt from Justel: the wording each article had before its first amendment (archived versions\n'
           f'001-026) and, for articles not amended before 2008-12-02, their wording in the oldest consolidated\n'
           f'version. Current text sha256 {sha_cur}.\n\n'
           f'Kind: constitution\nEnacted: 1994-02-17\nPublished: 1994-02-17\nIn-force: 1994-02-27\nSource: {CUR_URL}\n')
    prev_st = st
    for day, law, st in seq[1:]:
        changed = sorted(f for f in set(st) | set(prev_st) if st.get(f) != prev_st.get(f))
        num = law.replace('-', '').replace('/', '')
        ns = [n for n in range(1, 27) if idx[n][0] == law[:10] and any(f in arch[n] for f in changed)]
        what = 'inserted' if all(f not in prev_st for f in changed) else 'amended'
        srcs = ', '.join(f'{n:03d} (sha256 {sha[n][:16]})' for n in ns) or 'none (insertion)'
        commit(st, (f'L {law}', f'l-{law.replace("/", "-")}@ejustice.just.fgov.be.invalid'),
               f'{day}T12:00:00{brussels_tz(day)}',
               f'Gw.: {label(changed)} (L {law})\n\n'
               f'Herziening van de Grondwet van {law[:10]}: {label(changed)} {what}, in force from {day}.\n{intro}\n\n'
               f'Earlier wording from Justel archived version(s) {srcs}; new wording from the next archived\n'
               f'version or the consolidated text.\n\n'
               f'Law: L {law}\nKind: amendment\nEnacted: {law[:10]}\nIn-force: {day}\n'
               f'Source: {LAW_URL.format(num)}\nConsolidated: {CUR_URL}\n')
        prev_st = st
    for h, ad, an, ae, s, b, st in later:
        unix, tz = ad.split()
        kind = re.search(r'^Kind: (\S+)', b, re.M)
        inf = re.search(r'^In-force: (\S+)', b, re.M)
        lawm = re.search(r'^Law: (L \S+)', b, re.M)
        changed = sorted(f for f in set(st) | set(prev_st) if st.get(f) != prev_st.get(f))
        source = LAW_URL.format(lawm.group(1)[2:].replace('-', '').replace('/', '')) if lawm else CUR_URL
        subj = f'Gw.: {label(changed)} ({lawm.group(1)})' if lawm else f'Gw.: {label(changed)} (unexplained)'
        k = 'amendment' if lawm else (kind.group(1) if kind else 'publisher')
        commit(st, (an, ae), f'@{unix} {tz}',
               f'{subj}\n\nThe version in force from {inf.group(1)}, as held by commit {h[:10]}.\n{intro}\n\n'
               + (f'Law: {lawm.group(1)}\n' if lawm else '')
               + f'Kind: {k}\nIn-force: {inf.group(1)}\nSource: {source}\nConsolidated: {CUR_URL}\n')
        prev_st = st
    if tree_files(repo, parent) != main_files:
        sys.exit('final tree differs from main')
    git(repo, 'update-ref', 'refs/heads/main', parent)
    print('HEAD', parent)


if __name__ == '__main__':
    main()
