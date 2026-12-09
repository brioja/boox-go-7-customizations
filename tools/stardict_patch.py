#!/usr/bin/env python3
"""Show, replace or add headwords in a StarDict dictionary (dictzip .dict.dz).

  stardict_patch.py show  DIR WORD
  stardict_patch.py set   DIR WORD NEW.html    # replace an existing entry's HTML
  stardict_patch.py add   DIR WORD NEW.html    # add a new headword
  stardict_patch.py alias DIR FORM WORD        # make FORM (in .syn) look up WORD

A headword with several index entries (e.g. one per part of speech) is
addressed as WORD#N, N counting from 1 in index order; `show DIR WORD` lists them.

New HTML is appended to the data file; every other entry keeps its offset.
`add` inserts the index entry in the file's own sort order, shifts the .syn
references past it, and updates wordcount/idxfilesize in the .ifo; `alias`
inserts a .syn record and updates synwordcount. Delete BOOX's
*.dict.bgl.*.index caches on the device after copying, so the Dictionary app
rebuilds them.
"""
import bisect, glob, gzip, os, re, struct, sys, zlib

def read_idx(path):
    idx = open(path, 'rb').read(); out = []; i = 0
    while i < len(idx):
        j = idx.index(b'\0', i); off, sz = struct.unpack('>II', idx[j+1:j+9])
        out.append((idx[i:j].decode(), off, sz, j + 1)); i = j + 9
    return idx, out

def read_syn(path):
    syn = open(path, 'rb').read(); out = []; i = 0
    while i < len(syn):
        j = syn.index(b'\0', i); out.append((syn[i:j].decode(), struct.unpack('>I', syn[j+1:j+5])[0])); i = j + 5
    return out

def write_dictzip(data, path, chlen=58315):
    chunks = []; c = zlib.compressobj(9, zlib.DEFLATED, -15)
    for k in range(0, len(data), chlen):
        piece = c.compress(data[k:k+chlen])
        piece += c.flush(zlib.Z_FULL_FLUSH if k + chlen < len(data) else zlib.Z_FINISH)
        assert len(piece) < 65536; chunks.append(piece)
    sub = struct.pack('<HHH', 1, chlen, len(chunks)) + b''.join(struct.pack('<H', len(p)) for p in chunks)
    extra = b'RA' + struct.pack('<H', len(sub)) + sub
    with open(path, 'wb') as f:
        f.write(b'\x1f\x8b\x08\x04\0\0\0\0\x02\x03' + struct.pack('<H', len(extra)) + extra)
        f.write(b''.join(chunks))
        f.write(struct.pack('<II', zlib.crc32(data) & 0xffffffff, len(data) & 0xffffffff))

# Builds differ: some sort by ASCII-only case folding (g_ascii_strcasecmp), some fold
# non-ASCII letters too. Use whichever key the existing index is already sorted by.
KEYS = [lambda w: (w.encode().lower(), w.encode()), lambda w: (w.lower().encode(), w.encode())]

def sort_key(words):
    for k in KEYS:
        if all(k(a) <= k(b) for a, b in zip(words, words[1:])): return k
    sys.exit('index is not sorted by a known StarDict order')

def set_ifo(base, **vals):
    ifo = open(base + '.ifo').read()
    for k, v in vals.items(): ifo = re.sub(rf'(?m)^{k}=.*$', f'{k}={v}', ifo)
    open(base + '.ifo', 'w').write(ifo)

def write_data(base, data, newdata):
    write_dictzip(newdata, base + '.dict.dz.tmp')
    assert gzip.open(base + '.dict.dz.tmp').read() == newdata

def pick(ents, word):
    word, _, nth = word.partition('#')
    hits = [(n, e) for n, e in enumerate(ents) if e[0] == word]
    if nth: hits = hits[int(nth) - 1:int(nth)] if 0 < int(nth) <= len(hits) else []
    return word, hits

def main():
    cmd, d, word = sys.argv[1:4]
    base = glob.glob(d + '/*.ifo')[0][:-4]
    assert 'idxoffsetbits=64' not in open(base + '.ifo').read(), '64-bit idx not supported'
    idx, ents = read_idx(base + '.idx')
    if cmd == 'alias':
        target, hits = pick(ents, sys.argv[4])
        if len(hits) != 1: sys.exit(f'{target!r}: {len(hits)} index entries (need exactly 1; use WORD#N)')
        syn = read_syn(base + '.syn'); k = sort_key([s[0] for s in syn])
        if any(s == (word, hits[0][0]) for s in syn): sys.exit(f'{word!r} already points to {target!r}')
        pos = bisect.bisect_right([k(s[0]) for s in syn], k(word))
        syn.insert(pos, (word, hits[0][0]))
        open(base + '.syn.tmp', 'wb').write(b''.join(s.encode() + b'\0' + struct.pack('>I', n) for s, n in syn))
        os.replace(base + '.syn.tmp', base + '.syn'); set_ifo(base, synwordcount=len(syn))
        print(f'{word} -> {target}: alias added ({len(syn)} synonyms)'); return
    data = gzip.open(base + '.dict.dz').read()
    if cmd == 'add':
        if any(e[0] == word for e in ents): sys.exit(f'{word!r} already exists; use set')
        nb = open(sys.argv[4], 'rb').read().strip(); newdata = data + nb
        k = sort_key([e[0] for e in ents])
        pos = bisect.bisect_right([k(e[0]) for e in ents], k(word))
        rec = word.encode() + b'\0' + struct.pack('>II', len(data), len(nb))
        p = ents[pos][3] - len(ents[pos][0].encode()) - 1 if pos < len(ents) else len(idx)
        newidx = idx[:p] + rec + idx[p:]
        synpath = base + '.syn'
        if os.path.exists(synpath):
            syn = [(s, n + (n >= pos)) for s, n in read_syn(synpath)]
            open(synpath + '.tmp', 'wb').write(b''.join(s.encode() + b'\0' + struct.pack('>I', n) for s, n in syn))
        write_data(base, data, newdata)
        open(base + '.idx', 'wb').write(newidx)
        if os.path.exists(synpath): os.replace(synpath + '.tmp', synpath)
        os.replace(base + '.dict.dz.tmp', base + '.dict.dz')
        set_ifo(base, wordcount=len(ents) + 1, idxfilesize=len(newidx))
        print(f'{word}: added at index {pos} ({len(nb)} bytes)'); return
    word, hits = pick(ents, word)
    if cmd == 'show' and len(hits) > 1:
        for n, (_, (_, off, sz, _)) in enumerate(hits, 1): print(f'--- {word}#{n}'); print(data[off:off+sz].decode())
        return
    if len(hits) != 1: sys.exit(f'{word!r}: {len(hits)} index entries (need exactly 1; use WORD#N)')
    _, (_, off, sz, p) = hits[0]
    if cmd == 'show': print(data[off:off+sz].decode()); return
    nb = open(sys.argv[4], 'rb').read().strip()
    newdata = data + nb
    idx = bytearray(idx); idx[p:p+8] = struct.pack('>II', len(data), len(nb))
    write_data(base, data, newdata)
    open(base + '.idx', 'wb').write(idx)
    os.replace(base + '.dict.dz.tmp', base + '.dict.dz')
    print(f'{word}: replaced ({sz} -> {len(nb)} bytes)')

if __name__ == '__main__':
    main()
