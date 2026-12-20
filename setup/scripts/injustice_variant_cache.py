#!/usr/bin/env python3
"""Injustice setup: compiles deko3d_shaders.bin on the computer, so the console does not do it during the game.

    python injustice_variant_cache.py --variants data/variants.txt --glsl <glsl_opt> --uam <uam> --out deko3d_shaders.bin

variants.txt has one variant a line, "<vs|ps>_<HASH> id=value,..." (shader hashes and constants, no game data), written
by port/tools/deko3d_variant_cache.py --export-variants. The variant's text, its key and the file's layout are that
tool's, and the renderer's (banjo_renut_deko3d.cpp).
"""
import argparse
import concurrent.futures
import os
import struct
import subprocess
import tempfile

TAG = b'uam110-sw8-bnx7\0'  # banjo_renut_deko3d.cpp kCacheTag: changes with the NRO's compiler


def fnv1a64(data):
    h = 0xcbf29ce484222325
    for b in data:
        h = ((h ^ b) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h


def variant_text(glsl, pairs):
    defines = b''.join(b'#define SPIRV_CROSS_CONSTANT_ID_%d %du\n' % p for p in pairs)
    nl = glsl.find(b'\n')
    return glsl if not defines or nl < 0 else glsl[:nl + 1] + defines + glsl[nl + 1:]


def read_variants(path):
    with open(path, encoding='ascii') as f:
        for line in f:
            name, _, rest = line.strip().partition(' ')
            if name:
                yield name, [tuple(map(int, p.split('='))) for p in rest.split(',') if p]


def compile_one(uam, work, index, stage, text):
    src = os.path.join(work, f'{index}.glsl')
    out = os.path.join(work, f'{index}.dksh')
    with open(src, 'wb') as f:
        f.write(text)
    r = subprocess.run([uam, '-s', stage, '-o', out, src], capture_output=True)
    if r.returncode != 0 or not os.path.isfile(out):
        return None, (r.stdout + r.stderr).decode(errors='replace').strip()[:300]
    with open(out, 'rb') as f:
        data = f.read()
    os.remove(src)
    os.remove(out)
    return data, ''


def main():
    ap = argparse.ArgumentParser()
    for name in ('--variants', '--glsl', '--uam', '--out'):
        ap.add_argument(name, required=True)
    ap.add_argument('--jobs', type=int, default=max(1, (os.cpu_count() or 4) - 1))
    a = ap.parse_args()

    todo, sources, missing = {}, {}, 0
    for name, pairs in read_variants(a.variants):
        if name not in sources:
            path = os.path.join(a.glsl, name + '.glsl')
            sources[name] = None
            if os.path.isfile(path):
                with open(path, 'rb') as f:
                    sources[name] = f.read()
        if sources[name] is None:
            missing += 1
            continue
        text = variant_text(sources[name], pairs)
        todo[fnv1a64(text)] = ('vert' if name.startswith('vs_') else 'frag', text)

    entries, failed = {}, 0
    with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(a.out))) as work, \
            concurrent.futures.ThreadPoolExecutor(a.jobs) as pool:
        jobs = {pool.submit(compile_one, a.uam, work, i, stage, text): key
                for i, (key, (stage, text)) in enumerate(todo.items())}
        for job in concurrent.futures.as_completed(jobs):
            data, error = job.result()
            if data is None:
                failed += 1
                print(f'{jobs[job]:016X}: {error}')
            else:
                entries[jobs[job]] = data

    print(f'{len(entries)} variantes compiladas, {failed} falharam, {missing} sem shader')
    if not entries:
        raise SystemExit('nenhuma variante compilada')
    with open(a.out, 'wb') as f:
        f.write(b'BDKC' + struct.pack('<I', 1) + TAG)
        for key in sorted(entries):
            f.write(struct.pack('<QI', key, len(entries[key])) + entries[key])


if __name__ == '__main__':
    main()
