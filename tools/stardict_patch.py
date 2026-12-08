#!/usr/bin/env python3
"""Show or replace one headword's HTML in a StarDict dictionary (dictzip .dict.dz).

  stardict_patch.py show DIR WORD
  stardict_patch.py set  DIR WORD NEW.html     # rewrites DIR/*.idx and DIR/*.dict.dz in place

A headword with several index entries (e.g. one per part of speech) is
addressed as WORD#N, N counting from 1 in index order; `show DIR WORD` lists them.

The new HTML is appended to the data file and the index entry repointed; every
other entry keeps its offset. Delete BOOX's *.dict.bgl.*.index caches on the
device after copying, so the Dictionary app rebuilds them.
"""
import glob, gzip, struct, sys, zlib

def read_idx(path):
    idx = open(path, 'rb').read(); out = []; i = 0
    while i < len(idx):
        j = idx.index(b'\0', i); off, sz = struct.unpack('>II', idx[j+1:j+9])
        out.append((idx[i:j].decode(), off, sz, j + 1)); i = j + 9
    return idx, out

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

def main():
    cmd, d, word = sys.argv[1:4]
    base = glob.glob(d + '/*.ifo')[0][:-4]
    assert 'idxoffsetbits=64' not in open(base + '.ifo').read(), '64-bit idx not supported'
    idx, ents = read_idx(base + '.idx'); data = gzip.open(base + '.dict.dz').read()
    word, _, nth = word.partition('#')
    hits = [e for e in ents if e[0] == word]
    if nth: hits = hits[int(nth) - 1:int(nth)] if 0 < int(nth) <= len(hits) else []
    if cmd == 'show' and len(hits) > 1:
        for n, (_, off, sz, _) in enumerate(hits, 1): print(f'--- {word}#{n}'); print(data[off:off+sz].decode())
        return
    if len(hits) != 1: sys.exit(f'{word!r}: {len(hits)} index entries (need exactly 1; use WORD#N)')
    _, off, sz, p = hits[0]
    if cmd == 'show': print(data[off:off+sz].decode()); return
    nb = open(sys.argv[4], 'rb').read().strip()
    newdata = data + nb
    idx = bytearray(idx); idx[p:p+8] = struct.pack('>II', len(data), len(nb))
    write_dictzip(newdata, base + '.dict.dz.tmp')
    assert gzip.open(base + '.dict.dz.tmp').read() == newdata
    open(base + '.idx', 'wb').write(idx)
    import os; os.replace(base + '.dict.dz.tmp', base + '.dict.dz')
    print(f'{word}: replaced ({sz} -> {len(nb)} bytes)')

if __name__ == '__main__':
    main()
