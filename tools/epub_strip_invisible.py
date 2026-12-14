#!/usr/bin/env python3
"""Remove invisible joiner characters from EPUB text so NeoReader dictionary lookups work.

  epub_strip_invisible.py [--backup DIR] [--dry-run] BOOK.epub...

Spanish EPUBs often glue dialogue dashes to the neighbouring word with U+2060
WORD JOINER ("malhumor&#x2060;—"). When a selection reaches the word's last
letter, NeoReader includes the joiner in the dictionary query, so no panel opens
(confirmed on the Go 7, firmware 4.3.1, 2026-12-14). This strips U+2060,
U+200B ZERO WIDTH SPACE and U+FEFF from the book's (X)HTML files, whether written
as characters or as &#x…;/&#…; references, and rewrites the EPUB with the same
entry order (mimetype first, stored). Other files are copied unchanged.

Books with nothing to strip are left untouched, so running it again is harmless.
With --backup, each book that changes is first copied into DIR (an existing
backup is never overwritten). The new file is built locally, then copied over the
original and compared, which also works on an MTP (gvfs) mount.
"""
import argparse, os, re, shutil, sys, tempfile, zipfile

CODEPOINTS = (0x2060, 0x200B, 0xFEFF)
CHARS = re.compile('[' + ''.join(chr(c) for c in CODEPOINTS) + ']')
REFS = re.compile(r'&#(?:[xX]0*(?:2060|200[bB]|[fF][eE][fF][fF])|0*(?:8288|8203|65279));')
TEXT = ('.xhtml', '.html', '.htm')

def strip(data):
    t = data.decode('utf-8')
    t, n1 = REFS.subn('', t)
    t, n2 = CHARS.subn('', t)
    return t.encode('utf-8'), n1 + n2

def process(path, backup, dry_run):
    zin = zipfile.ZipFile(path)
    entries = []; total = 0
    for info in zin.infolist():
        data = zin.read(info)
        if info.filename.lower().endswith(TEXT):
            data, n = strip(data); total += n
        entries.append((info, data))
    name = os.path.basename(path)
    if not total or dry_run:
        print(f'{total:6d}  {name}' + ('' if total else '  (unchanged)')); return total
    if backup:
        os.makedirs(backup, exist_ok=True)
        dest = os.path.join(backup, name)
        if not os.path.exists(dest): shutil.copyfile(path, dest)
    fd, tmp = tempfile.mkstemp(suffix='.epub'); os.close(fd)
    try:
        with zipfile.ZipFile(tmp, 'w') as zout:
            for info, data in entries:
                zout.writestr(info, data, compress_type=zipfile.ZIP_STORED if info.filename == 'mimetype' else info.compress_type)
        z = zipfile.ZipFile(tmp)
        assert z.namelist()[0] == 'mimetype' and z.testzip() is None
        shutil.copyfile(tmp, path)
        with open(tmp, 'rb') as a, open(path, 'rb') as b:
            assert a.read() == b.read(), f'{path}: copy differs'
    finally:
        os.remove(tmp)
    print(f'{total:6d}  {name}'); return total

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--backup', help='copy each book here before changing it')
    ap.add_argument('--dry-run', action='store_true', help='only count')
    ap.add_argument('books', nargs='+')
    a = ap.parse_args()
    total = sum(process(p, a.backup, a.dry_run) for p in a.books)
    print(f'{total:6d}  removed in total' if not a.dry_run else f'{total:6d}  would be removed')

if __name__ == '__main__':
    main()
