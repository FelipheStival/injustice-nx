#!/usr/bin/env python3
"""Injustice: the shaders Direct3D changes while the game runs are in no game file. This makes (and applies) a patch
that rebuilds them from the shaders that are: copies from those, plus the few bytes found in none of them.

  make:   injustice_shader_patch.py make <full dump> <scanned from game files> <patch file>
  apply:  injustice_shader_patch.py apply <scanned from game files (also the output)> <patch file>

The patch holds game-derived bytes (the ones no file has). Files: {vs,ps}_<xxh3_64>.bin.
"""
import base64
import hashlib
import json
import os
import sys
import zlib

SEED = 8   # bytes a copy must match to be taken


def make(full, scan, patch):
    names = sorted(os.listdir(scan))
    data = {n: open(os.path.join(scan, n), 'rb').read() for n in names}
    index = {}
    for n in names:
        b = data[n]
        for i in range(0, len(b) - SEED + 1, 4):
            index.setdefault(b[i:i + SEED], (n, i))
    shaders, literal_bytes = {}, 0
    for m in sorted(set(os.listdir(full)) - set(names)):
        b = open(os.path.join(full, m), 'rb').read()
        ops, literal, i = [], bytearray(), 0
        while i < len(b):
            hit = index.get(b[i:i + SEED]) if len(b) - i >= SEED else None
            if hit:
                if literal:
                    ops.append(base64.b64encode(bytes(literal)).decode())
                    literal_bytes += len(literal)
                    literal = bytearray()
                src, j = hit
                s, n = data[src], SEED
                while i + n < len(b) and j + n < len(s) and b[i + n] == s[j + n]:
                    n += 1
                ops.append([src, j, n])
                i += n
            else:
                literal += b[i:i + 4]
                i += 4
        if literal:
            ops.append(base64.b64encode(bytes(literal)).decode())
            literal_bytes += len(literal)
        shaders[m] = {'sha256': hashlib.sha256(b).hexdigest(), 'ops': ops}
    with open(patch, 'wb') as f:
        f.write(zlib.compress(json.dumps(shaders, separators=(',', ':')).encode(), 9))
    print(f'patch: {len(shaders)} shaders, {literal_bytes} literal bytes, {os.path.getsize(patch)} bytes')


def apply(scan, patch):
    with open(patch, 'rb') as f:
        shaders = json.loads(zlib.decompress(f.read()))
    cache = {}

    def source(n):
        if n not in cache:
            with open(os.path.join(scan, os.path.basename(n)), 'rb') as f:
                cache[n] = f.read()
        return cache[n]

    for name, entry in shaders.items():
        out = bytearray()
        for op in entry['ops']:
            if isinstance(op, str):
                out += base64.b64decode(op)
            else:
                out += source(op[0])[op[1]:op[1] + op[2]]
        if hashlib.sha256(out).hexdigest() != entry['sha256']:
            raise ValueError(f'patched shader {name} does not match: are these the files of the same game version?')
        with open(os.path.join(scan, os.path.basename(name)), 'wb') as f:
            f.write(out)
    return len(shaders)


if __name__ == '__main__':
    if len(sys.argv) == 5 and sys.argv[1] == 'make':
        make(*sys.argv[2:])
    elif len(sys.argv) == 4 and sys.argv[1] == 'apply':
        print(f'{apply(*sys.argv[2:])} shaders rebuilt')
    else:
        sys.exit(__doc__)
