#!/usr/bin/env python3
"""Record the drafts Brandon approved for a later day, and check them before publishing.

  approved.py add DATE WORD "edit summary"   # only after he has seen and approved the draft
  approved.py check [DATE]                   # default: today; prints OK or HOLD for each page

A page is OK only if the draft is exactly the approved text and the live page is still at the
base revision (0 = no page yet). Drafts: ~/.local/share/boox-dict-patches/queue/WORD.wiki
"""
import datetime, hashlib, json, os, sys, urllib.parse, urllib.request
Q = os.path.expanduser('~/.local/share/boox-dict-patches/queue/')
F = Q + 'approved.json'

def sha(word):
    try: return hashlib.sha256(open(f'{Q}{word}.wiki', 'rb').read()).hexdigest()
    except FileNotFoundError: return None

def live(words):
    q = urllib.parse.urlencode(dict(action='query', format='json', formatversion=2, prop='revisions',
                                    rvprop='ids', titles='|'.join(words)))
    r = urllib.request.Request('https://es.wiktionary.org/w/api.php?' + q, headers={'User-Agent': 'dict-check/1.0'})
    pages = json.load(urllib.request.urlopen(r, timeout=30))['query']['pages']
    return {p['title']: 0 if p.get('missing') else p['revisions'][0]['revid'] for p in pages}

def main():
    data = json.load(open(F)) if os.path.exists(F) else {}
    a = sys.argv[1:]
    if a[:1] == ['add'] and len(a) == 4:
        _, date, word, summary = a
        datetime.date.fromisoformat(date)
        if not sha(word): sys.exit(f'no draft: {word}.wiki')
        data.setdefault(date, {})[word] = dict(summary=summary, sha256=sha(word), base=live([word])[word])
        json.dump(data, open(F, 'w'), ensure_ascii=False, indent=1)
        print(date, word, data[date][word])
    elif a[:1] == ['check'] and len(a) <= 2:
        date = a[1] if len(a) == 2 else datetime.date.today().isoformat()
        day = data.get(date, {})
        if not day: print(f'{date}: nothing approved')
        now = live(list(day)) if day else {}
        for w, d in day.items():
            why = ('draft differs from the approved text' if sha(w) != d['sha256'] else
                   f"live page changed: {d['base']} -> {now.get(w)}" if now.get(w) != d['base'] else '')
            print(f"{'HOLD' if why else 'OK'} {w} | base {d['base']} | {d['summary']}" + (f' | {why}' if why else ''))
    else: sys.exit(__doc__)

if __name__ == '__main__':
    main()
