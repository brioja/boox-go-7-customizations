#!/usr/bin/env python3
"""Pick today's Wikcionario words from the book audit list.

  daily_words.py POSITION [DATE] # reading position in %, e.g. 10.6; DATE for another day's draw
  daily_words.py done WORD...    # mark words as finished (published or declined)

The number of pages for the day is random from 3 to 8, fixed for each date. Words come
in reading order from POSITION on: first those with no usable definition or a misleading
one (groups A and B), then the unclear ones (C). Typos (D) are only listed on request.
"""
import datetime, json, os, random, sys
D = os.path.expanduser('~/.local/share/boox-dict-patches/audit/')
DONE = D + 'done.txt'

def main():
    done = set(open(DONE).read().split('\n')) if os.path.exists(DONE) else set()
    rows = json.load(open(D + 'final.json'))
    if len(sys.argv) < 2: sys.exit(__doc__)
    if sys.argv[1] == 'done':
        words = sys.argv[2:]; unknown = [w for w in words if w not in {r['lemma'] for r in rows}]
        if unknown: sys.exit(f'not in the list: {", ".join(unknown)} (nothing marked)')
        with open(DONE, 'a') as f: f.writelines(w + '\n' for w in words if w not in done)
        return
    pos = float(sys.argv[1]); today = sys.argv[2] if len(sys.argv) > 2 else datetime.date.today().isoformat()
    n = random.Random(today).randint(3, 8)
    left = [r for r in rows if r['group'] in 'ABC' and r['lemma'] not in done]
    ahead = [r for r in left if (r['pct'] or 0) >= pos]
    ahead.sort(key=lambda r: (r['group'] == 'C', r['pct']))
    print(f'{today}: {n} pages that day in total, screenshot fixes included ({len(ahead)} words left ahead of {pos}%)')
    for i, r in enumerate(ahead[:n + 4]):
        if i == n: print('reserve, if one is already fixed or cannot be sourced:')
        print(f"  {r['lemma']} [{r['group']}, {r['kind']}] {r['pct']}% x{r['n']}: {r['fix']}")

if __name__ == '__main__':
    main()
