#!/usr/bin/env python3
"""List words ahead of the reader whose every Wikcionario entry has no definition text,
then the words the dictionary has no entry for at all.

  scan_ahead.py DICTDIR BOOK.epub ANCHOR

ANCHOR is a phrase from the page being read (the last looked-up passage). Prints the
reading position, then one line per lemma group: first token offset after the anchor,
occurrence count and the forms seen, most useful (nearest, most frequent) first.
"""
import collections, glob, gzip, html, os, re, sys, tempfile, zipfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stardict_patch as sp

def book_text(epub):
    z = zipfile.ZipFile(epub)
    opf = next(n for n in z.namelist() if n.endswith('.opf')); o = z.read(opf).decode()
    man = {}
    for item in re.findall(r'<item\b[^>]*>', o):
        i = re.search(r'id="([^"]+)"', item); h = re.search(r'href="([^"]+)"', item)
        if i and h: man[i[1]] = h[1]
    base = os.path.dirname(opf); out = []
    for idref in re.findall(r'<itemref[^>]*idref="([^"]+)"', o):
        h = z.read(os.path.normpath(os.path.join(base, man[idref])).replace(os.sep, '/')).decode('utf-8')
        h = re.sub(r'(?s)<head.*?</head>', '', h)
        out.append(re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))))
    return '\n'.join(out)

def main():
    d, epub, anchor = sys.argv[1:4]
    base = glob.glob(d + '/*.ifo')[0][:-4]
    _, ents = sp.read_idx(base + '.idx'); syn = sp.read_syn(base + '.syn') if os.path.exists(base + '.syn') else []
    data = gzip.open(base + '.dict.dz').read()
    txt = book_text(epub); k = txt.find(anchor)
    if k < 0: sys.exit(f'anchor {anchor!r} not found')
    print(f'position: {100 * k / len(txt):.1f}%')
    byw = collections.defaultdict(set)
    for n, e in enumerate(ents): byw[e[0]].add(n)
    for s, n in syn: byw[s].add(n)
    def filled(n):
        dd = re.findall(r'(?s)<dd>(.*?)</dd>', data[ents[n][1]:ents[n][1] + ents[n][2]].decode())
        return sum(1 for x in dd if re.sub(r'(?s)<ul>.*?</ul>|<[^>]+>|\s', '', x))
    words = re.findall(r'[a-záéíóúüñ]+', txt[k:].lower()); cnt = collections.Counter(words); first = {}
    for i, w in enumerate(words): first.setdefault(w, i)
    groups = collections.defaultdict(list)
    for w in cnt:
        ns = byw.get(w)
        if ns and not any(filled(n) for n in ns):
            groups[min(ents[n][0] for n in ns)].append(w)
    rows = sorted(groups.items(), key=lambda g: min(first[w] for w in g[1]))
    for lemma, ws in rows:
        print(f'{min(first[w] for w in ws):7} x{sum(cnt[w] for w in ws):<3} {lemma:16} {",".join(sorted(ws, key=first.get))}')
    # Forms no headword or .syn entry reaches at all (no Wikcionario page, or a form the
    # build does not list). Leave out names (never written in lowercase in the rest of the
    # book) and verb forms with attached pronouns (haberlo, déjalo: a known build gap).
    lower = {w.lower() for w in byw}
    known = lambda w: w in byw or w in lower
    lowercase_seen = set(re.findall(r'\b[a-záéíóúüñ]+', txt[k:]))
    unaccent = str.maketrans('áéíóú', 'aeiou')
    def clitic(w):
        for m in re.finditer(r'(?:me|te|se|nos|os)?(?:lo|la|le|los|las|les)$|(?:me|te|se|nos|os)$', w):
            stem = w[:m.start()]
            if len(stem) > 2 and (known(stem) or known(stem.translate(unaccent))): return True
        return False
    missing = sorted((w for w in cnt if not known(w) and w in lowercase_seen and not clitic(w)), key=first.get)
    print(f'missing: {len(missing)}')
    for w in missing:
        print(f'{first[w]:7} x{cnt[w]:<3} {w}')

if __name__ == '__main__':
    main()
