"""Writes the Justel modification notes of the Constitution to grondwet/notes.json (Dutch) and
constitution/notes.json (French), adds one line about them to each folder's README.md, and optionally commits.

    python -X utf8 tools/constitution/justel_notes.py --src DIR [--commit]

What it does
1. Reads the consolidated Constitution as Justel publishes it (downloaded into DIR when missing):
   NL https://www.ejustice.just.fgov.be/eli/grondwet/1994/02/17/1994021048/justel (justel_gw_nl.html),
   FR https://www.ejustice.just.fgov.be/eli/constitution/1994/02/17/1994021048/justel (justel_const_fr.html),
   and the Justel record of the law of 15 June 1899 (justel1899.html,
   https://www.ejustice.just.fgov.be/eli/loi/1899/06/15/1899061501/justel).
2. Cuts the text at every article anchor (Art.N) and heading anchor (titles, chapters, sections) and keeps, for
   each, Justel's modification notes as printed: "<W 2002-12-17/44, art. 1, 016; Inwerkingtreding : 01-01-2004>",
   including numbered notes "(1)<...>". notes.json gets {"provision", "note", "source"} per note, in text order.
3. status: the transitional provision of article 157 (applying until the repeal of the law of 15 June 1899) is
   spent: Justel records that law as repealed by L 2003-04-10/59, art. 108, in force 1 January 2004.
4. Prints the counts per language and whether both languages have notes on the same articles (Justel's French
   text has one more note than the Dutch: the 1996 insertion note of article 118bis).
5. --commit: one commit, Kind: documentation, author and committer Lexifina, dated now.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = {
    'nl': ('grondwet', 'justel_gw_nl.html', 'https://www.ejustice.just.fgov.be/eli/grondwet/1994/02/17/1994021048/justel'),
    'fr': ('constitution', 'justel_const_fr.html',
           'https://www.ejustice.just.fgov.be/eli/constitution/1994/02/17/1994021048/justel'),
}
LAW1899 = 'https://www.ejustice.just.fgov.be/eli/loi/1899/06/15/1899061501/justel'
LINE = {
    'nl': 'Wijzigingsnotities: notes.json bevat de wijzigingsnotities van Justel per artikel en per opschrift, en de '
          'status van de overgangsbepaling van artikel 157 (uitgewerkt sinds 1 januari 2004).',
    'fr': 'Notes de modification : notes.json reprend les notes de modification de Justel par article et par intitulé, '
          'et le statut de la disposition transitoire de l\'article 157 (épuisée depuis le 1er janvier 2004).',
}


def page(src: Path, name: str, url: str) -> str:
    f = src / name
    if not f.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}),
                                    timeout=90) as r:
            f.write_bytes(r.read())
    return f.read_bytes().decode('latin-1')


def plain(s: str) -> str:
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def notes(t: str, url: str) -> list[dict]:
    body = t[t.index('id="list-title-3"'):]
    out = []
    # article anchors <A NAME='Art.157bis' ...> and heading anchors <A NAME='LNK0026' HREF='#LNKR0026'>HOOFDSTUK VI.</A>
    pieces = re.split(r"(<A NAME='(?:Art\.[^']+|LNK\d+)'[^>]*>(?:[^<]*</A>)?)", body)
    current = None
    for p in pieces:
        m = re.match(r"<A NAME='(Art\.([^']+)|LNK\d+)'[^>]*>([^<]*)(?:</A>)?", p)
        if m:
            current = f'Art. {m.group(2)}' if m.group(2) else plain(m.group(3)).rstrip('.')
            continue
        if current is None:
            continue
        for n in re.findall(r'(?:\(\d+\))?<[^<>]{5,}>', plain(p)):
            out.append({'provision': current, 'note': n, 'source': url})
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--src', type=Path, required=True)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    law = plain(page(a.src, 'justel1899.html', LAW1899))
    if 'L 2003-04-10/59, art. 108' not in law or '01-01-2004' not in law:
        sys.exit('repeal of the law of 15 June 1899 not found on its Justel page')
    status = {
        'nl': {'provision': 'Art. 157, overgangsbepaling', 'state': 'spent',
               'by': 'opheffing van de wet van 15 juni 1899 houdende titel I en II van het Wetboek van '
                     'strafrechtspleging voor het leger door W 2003-04-10/59, art. 108',
               'date': '2004-01-01', 'source': LAW1899},
        'fr': {'provision': 'Art. 157, disposition transitoire', 'state': 'spent',
               'by': 'abrogation de la loi du 15 juin 1899 comprenant les titres I et II du Code de procédure pénale '
                     'militaire par L 2003-04-10/59, art. 108',
               'date': '2004-01-01', 'source': LAW1899},
    }
    got = {}
    for lang, (folder, name, url) in SRC.items():
        ns = notes(page(a.src, name, url), url)
        got[lang] = ns
        d = ROOT / folder
        (d / 'notes.json').write_text(json.dumps({'status': [status[lang]], 'notes': ns}, ensure_ascii=False,
                                                 indent=2) + '\n', encoding='utf-8', newline='\n')
        readme = subprocess.run(['git', '-C', str(ROOT), 'show', f'HEAD:{folder}/README.md'], capture_output=True,
                                check=True).stdout.decode('utf-8')
        if LINE[lang] not in readme:
            readme = readme.rstrip('\n') + '\n\n' + LINE[lang] + '\n'
        (d / 'README.md').write_text(readme, encoding='utf-8', newline='\n')
        print(f'{lang}: {len(ns)} notes on {len({n["provision"] for n in ns})} provisions')
    same = [n['provision'] for n in got['nl'] if n['provision'].startswith('Art.')] == \
        [n['provision'] for n in got['fr'] if n['provision'].startswith('Art.')]
    print('same article notes in both languages:', same)
    if a.commit:
        env = dict(os.environ, GIT_AUTHOR_NAME='Lexifina', GIT_AUTHOR_EMAIL='belgium-law@lexifina.com',
                   GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL='belgium-law@lexifina.com')
        env.pop('GIT_AUTHOR_DATE', None)
        env.pop('GIT_COMMITTER_DATE', None)
        msg = ('grondwet/ and constitution/: Justel modification notes (notes.json)\n\n'
               'The modification notes Justel prints in the consolidated Constitution, per article and heading, in\n'
               'Dutch and French, and the status of the transitional provision of article 157.\n\n'
               f'Source: {SRC["nl"][2]}\n'
               f'Source: {SRC["fr"][2]}\n'
               f'Source: {LAW1899}\n'
               'Kind: documentation\n')
        subprocess.run(['git', '-C', str(ROOT), 'add', '--sparse', '--', 'grondwet/notes.json', 'grondwet/README.md',
                        'constitution/notes.json', 'constitution/README.md', 'tools/constitution/justel_notes.py'],
                       check=True, env=env)
        subprocess.run(['git', '-C', str(ROOT), '-c', 'user.name=Lexifina', '-c', 'user.email=belgium-law@lexifina.com',
                        'commit', '-q', '-F', '-'], input=msg.encode('utf-8'), check=True, env=env)
    return 0


if __name__ == '__main__':
    sys.exit(main())
