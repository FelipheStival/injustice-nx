#!/usr/bin/env python3
"""Injustice setup: tools/deko3d_shaders.py's SPIR-V -> GLSL step with the SPIRV-Cross of the setup package and no uam
(the console compiles the GLSL itself). Stops when a shader fails."""
import argparse
import concurrent.futures
import os
import sys

import deko3d_shaders as d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--spirv', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--cross', required=True)
    ap.add_argument('--jobs', type=int, default=4)
    a = ap.parse_args()
    d.SPIRV_CROSS = a.cross
    d.NO_UAM = True
    for sub in ('vk', 'glsl', 'dksh'):
        os.makedirs(os.path.join(a.out, sub), exist_ok=True)
    spvs = sorted(os.path.join(a.spirv, f) for f in os.listdir(a.spirv) if f.endswith('.spv'))
    with concurrent.futures.ThreadPoolExecutor(a.jobs) as ex:
        failed = [r for r in ex.map(lambda s: d.one(s, a.out), spvs) if r[1]]
    print(f'{len(spvs)} shaders, {len(failed)} failed')
    for stem, reason, detail, _, _ in failed[:20]:
        print(stem, reason, detail)
    if failed or not spvs:
        sys.exit(1)


if __name__ == '__main__':
    main()
