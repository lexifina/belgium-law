"""Appends three fixes to the Belgian Constitution in the belgium-law repository (append-only: new commits on main).

    python -X utf8 append.py --repo DIR [--src DIR] [--offline] [--dry-run]

The official coordinated texts are read from Justel (SPF Justice): the Dutch Grondwet and the French Constitution.
The pages are saved to --src (default: a src/ folder beside the repository) and their sha256 is written into the
commit messages and the folders' README.md.

1. grondwet/art-001.md: Art. 1 ("België is een federale Staat, ...") was missing from every Dutch version. It is
   restored by a correction commit (Kind: correction, read by tools/on.py) for the days 2008-12-02..2026-07-23; the
   article is unchanged since the coordination of 17 February 1994.
2. grondwet/art-195.md: the Dutch Art. 195 still held the 2012 transitional provision. The revision of 15 July 2026
   (W 2026-07-15/04, in force 2026-07-24) is added as an ordinary commit.
3. constitution/art-195.md: the French Art. 195 for the version in force from 2026-07-24 held only the new
   transitional provision; its five paragraphs on the revision procedure were missing. A correction commit restores
   the full article. This file is added in the same commit.

Gates (the script stops before committing if one fails): the first five paragraphs of the new Dutch and French
Art. 195 equal those the repository already holds; the French transitional provision equals the one already held;
both new transitional provisions name the Chambers formed after 9 June 2024.

Commits are dated noon Europe/Brussels on the In-force day; the committer is Lexifina, dated now.
"""
import argparse
import datetime as dt
import hashlib
import html
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

NL_URL = 'https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&lg_txt=n&cn_search=1994021730'
FR_URL = 'https://www.ejustice.just.fgov.be/eli/constitution/1994/02/17/1994021048/justel'
LAW_NL_URL = 'https://www.ejustice.just.fgov.be/cgi_loi/article.pl?language=nl&lg_txt=n&cn_search=2026071504'
SUPERSEDES = '41dc35bb02dcc6cde397d51e7f0477e7295f4ee5'  # "Const.: Art. 195 (L 2026-07-15/04)"
LAW_AUTHOR = ('L 2026-07-15/04', 'l-2026-07-15-04@ejustice.just.fgov.be.invalid')
GW_AUTHOR = ('Gecoördineerde Grondwet 1994', 'grondwet-1994@ejustice.just.fgov.be.invalid')


def fetch(url: str, path: Path, offline: bool) -> bytes:
    if not path.exists():
        if offline:
            sys.exit(f'missing {path} (--offline)')
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    return path.read_bytes()


def articles(raw: bytes) -> dict[str, list[str]]:
    """{article number: lines} from a Justel page, in the repository's form: amendment markers, notes and the
    footnotes after the article removed, one paragraph per line, no space before a colon or semicolon."""
    s = raw.decode('cp1252')
    s = re.sub(r'\[\s*<sup>.*?</sup>\s*', '', s, flags=re.S)
    s = re.sub(r'\s*\]\s*<sup>.*?</sup>', '', s, flags=re.S)
    marks = list(re.finditer(r"NAME='Art\.([^']+)'", s))
    out = {}
    for k, m in enumerate(marks):
        end = s.rfind('<', 0, marks[k + 1].start()) if k + 1 < len(marks) else len(s)  # the next <A NAME=...>
        t = s[m.start():end].split('----------')[0]
        t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
        t = html.unescape(re.sub(r'<[^>]*>', '', t.split('>', 1)[1]))
        t = re.sub(r'^\s*(Art\.|Article|Artikel)\s+\S+?\.\s*', '', t)
        lines = [re.sub(r'\s+([:;])', r'\1', re.sub(r'\s+', ' ', x)).strip() for x in t.split('\n')]
        lines = [x for x in lines if x]
        while lines and re.match(r'(TITRE|TITEL|HOOFDSTUK|CHAPITRE|AFDELING|SECTION|ANNEXES|BIJLAGEN)\b', lines[-1], re.I):
            lines.pop()
        out[m.group(1)] = lines
    return out


def git(repo: Path, *args: str, env=None) -> str:
    r = subprocess.run(['git', *args], cwd=repo, capture_output=True, text=True, encoding='utf-8', env=env)
    if r.returncode:
        sys.exit(f'git {args[0]} failed: {r.stderr.strip()[:300]}')
    return r.stdout


def write(repo: Path, rel: str, text: str):
    (repo / rel).write_text(text, encoding='utf-8', newline='\n')


def read(repo: Path, rel: str) -> str:
    return (repo / rel).read_text(encoding='utf-8')


def commit(repo: Path, paths: list[str], author: tuple[str, str], day: str, message: str, dry: bool):
    if dry:
        print(f'--- would commit {paths} as {author[0]} on {day}\n{message}')
        return
    git(repo, 'add', '--', *paths)
    tz = '+0200' if '04-01' <= day[5:] <= '10-25' else '+0100'
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+0000')
    env = {**os.environ, 'GIT_AUTHOR_NAME': author[0], 'GIT_AUTHOR_EMAIL': author[1],
           'GIT_AUTHOR_DATE': f'{day}T12:00:00{tz}', 'GIT_COMMITTER_NAME': 'Lexifina',
           'GIT_COMMITTER_EMAIL': 'belgium-law@lexifina.com', 'GIT_COMMITTER_DATE': now}
    subprocess.run(['git', '-c', 'user.name=Lexifina', '-c', 'user.email=belgium-law@lexifina.com', 'commit', '-q',
                    '-F', '-'], cwd=repo, input=message, text=True, encoding='utf-8', env=env, check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', type=Path)
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    repo = a.repo.resolve()
    src = (a.src or repo.parent / 'src').resolve()
    nl_raw = fetch(NL_URL, src / 'grondwet-nl.html', a.offline)
    fr_raw = fetch(FR_URL, src / 'constitution-fr.html', a.offline)
    nl_sha, fr_sha = hashlib.sha256(nl_raw).hexdigest(), hashlib.sha256(fr_raw).hexdigest()
    nl, fr = articles(nl_raw), articles(fr_raw)
    retrieved = dt.date.today().isoformat()

    # Gates.
    old_nl = read(repo, 'grondwet/art-195.md').splitlines()
    old_fr = read(repo, 'constitution/art-195.md').splitlines()
    assert nl['195'][:5] == old_nl[:5], 'Dutch Art. 195, first five paragraphs differ'
    assert len(fr['195']) > 5 and fr['195'][5:] == old_fr, 'French transitional provision differs'
    assert '9 juni 2024' in nl['195'][6] and '9 juin 2024' in fr['195'][6], 'not the 2026 transitional provision'
    assert nl['1'] == ['België is een federale Staat, samengesteld uit de gemeenschappen en de gewesten.'], nl['1']
    assert not (repo / 'grondwet/art-001.md').exists(), 'grondwet/art-001.md already present'

    note_nl = f'\nArt. 1 and Art. 195 checked against the official coordinated text on Justel (<{NL_URL}>), retrieved {retrieved}, sha256 {nl_sha}.\n'
    note_fr = f'\nArt. 195 checked against the official coordinated text on Justel (<{FR_URL}>), retrieved {retrieved}, sha256 {fr_sha}.\n'

    # 1. Gw. Art. 1, a correction for every Dutch version held.
    write(repo, 'grondwet/art-001.md', '\n'.join(nl['1']) + '\n')
    readme = read(repo, 'grondwet/README.md')
    readme = readme.replace('| Art. 2 | [art-002.md]', '| Art. 1 | [art-001.md](art-001.md) | 0 |  |\n| Art. 2 | [art-002.md]', 1)
    write(repo, 'grondwet/README.md', readme.rstrip('\n') + '\n' + note_nl)
    commit(repo, ['grondwet/art-001.md', 'grondwet/README.md'], GW_AUTHOR, '2008-12-02', f'''Correction: Gw. Art. 1, versions in force from 2008-12-02

De gecoördineerde Grondwet (17 februari 1994): Art. 1 was missing from every version held. Its wording
is unchanged since the coordination of 17 February 1994 (in force 1994-02-27); the French text has it
in constitution/art-001.md.

The history is not re-sorted: readers apply this commit to the days in its Corrects range. From
2026-07-24 the next commit carries the article.

Official text from Justel (SPF Justice), retrieved {retrieved}, sha256 {nl_sha}.

Kind: correction
Kind: constitution
In-force: 2008-12-02
Corrects: grondwet 2008-12-02..2026-07-23
Reason: provision missing from the text first published, restored from the official source
Act-path: grondwet
Files: grondwet/art-001.md
Source: {NL_URL}
''', a.dry_run)

    # 2. Gw. Art. 195, the revision of 15 July 2026.
    write(repo, 'grondwet/art-195.md', '\n'.join(nl['195']) + '\n')
    readme = read(repo, 'grondwet/README.md')
    readme = re.sub(r'(\d+) versions, from 2008-12-02 \(latest in force: [\d-]+\)',
                    lambda m: f'{int(m.group(1)) + 1} versions, from 2008-12-02 (latest in force: 2026-07-24)', readme, count=1)
    readme = readme.replace('| Art. 195 | [art-195.md](art-195.md) | 1 | 2012-04-06 |',
                            '| Art. 195 | [art-195.md](art-195.md) | 2 | 2026-07-24 |')
    write(repo, 'grondwet/README.md', readme)
    commit(repo, ['grondwet/art-195.md', 'grondwet/README.md'], LAW_AUTHOR, '2026-07-24', f'''Gw.: Art. 195 (L 2026-07-15/04)

Herziening van de Grondwet van 15 juli 2026: the transitional provision of Art. 195 is replaced. The
Chambers formed after the renewal of 9 June 2024 may revise Art. 36, Art. 74, Art. 100 (second
paragraph, third sentence), Art. 143 § 2 and Art. 198, only in the sense stated.

Gw., changed: Art. 195

Official text from Justel (SPF Justice), retrieved {retrieved}, sha256 {nl_sha}.

Law: L 2026-07-15/04
Kind: constitution
Enacted: 2026-07-15
In-force: 2026-07-24
Source: {NL_URL}
Affecting: Gw. Art. 195
Amending-act: {LAW_NL_URL}
''', a.dry_run)

    # 3. Const. Art. 195, a correction of the version in force from 2026-07-24.
    write(repo, 'constitution/art-195.md', '\n'.join(fr['195']) + '\n')
    write(repo, 'constitution/README.md', read(repo, 'constitution/README.md').rstrip('\n') + '\n' + note_fr)
    me = Path(__file__).resolve()
    tool = repo / 'tools/constitution/append.py'
    if me != tool:
        tool.parent.mkdir(parents=True, exist_ok=True)
        tool.write_bytes(me.read_bytes())
    commit(repo, ['constitution/art-195.md', 'constitution/README.md', 'tools/constitution/append.py'], LAW_AUTHOR,
           '2026-07-24', f'''Correction: Const. Art. 195, version in force from 2026-07-24

La Constitution coordonnée: Art. 195 as published for the version in force from 2026-07-24 held only
the new transitional provision; its five paragraphs on the revision procedure were missing. The files
of this commit hold the full article from the official text. It supersedes {SUPERSEDES[:12]}
("Const.: Art. 195 (L 2026-07-15/04)").

tools/constitution/append.py recreates this commit and the two before it.

Official text from Justel (SPF Justice), retrieved {retrieved}, sha256 {fr_sha}.

Kind: correction
Kind: constitution
In-force: 2026-07-24
Corrects: constitution 2026-07-24..
Supersedes: {SUPERSEDES}
Reason: text corrected from the official source
Act-path: constitution
Files: constitution/art-195.md
Source: {FR_URL}
''', a.dry_run)


if __name__ == '__main__':
    main()
