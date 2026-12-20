#!/usr/bin/env python3
"""Injustice: Gods Among Us para Nintendo Switch: monta a pasta do cartão SD a partir da sua cópia do jogo (Xbox 360, extraída).

    python setup.py                      pergunta a pasta do jogo
    python setup.py --game D:\\Injustice --out sd

Só a biblioteca padrão do Python. Os programas auxiliares vêm em bin/<windows|macos|linux>/.
"""
import argparse
import hashlib
import io
import os
import shutil
import subprocess
import sys
import time
import urllib.request
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
OS = {'win32': 'windows', 'darwin': 'macos'}.get(sys.platform, 'linux')
EXE = '.exe' if OS == 'windows' else ''
NEEDED = ('default.xex', 'Asset')
# Microsoft's DirectX Shader Compiler, the official release, checked by SHA-256
DXC_URL = ('https://github.com/microsoft/DirectXShaderCompiler/releases/download/v1.9.2609/'
           'dxc_2026_09_29.zip')
DXC_SHA256 = 'ad31b1fc8443175d204f77a611fdb3ef2ec42759bdc2f1167368de24a4a7e7f1'


def get_dxc(bin_dir):
    dll = os.path.join(bin_dir, 'dxcompiler.dll')
    if os.path.isfile(dll):
        return
    print('Baixando o compilador de shaders da Microsoft (31 MB)...', flush=True)
    try:
        with urllib.request.urlopen(DXC_URL, timeout=120) as r:
            data = r.read()
    except OSError as e:
        fail(f'não consegui baixar {DXC_URL}: {e}')
    if hashlib.sha256(data).hexdigest() != DXC_SHA256:
        fail('o arquivo baixado não confere com o esperado. Tente de novo.')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        # Microsoft's zip writes its names with backslashes
        name = next(n for n in z.namelist() if n.replace('\\', '/') == 'bin/x64/dxcompiler.dll')
        content = z.read(name)
    os.makedirs(bin_dir, exist_ok=True)
    with open(dll, 'wb') as f:
        f.write(content)


def fail(message):
    print('\nERRO: ' + message)
    raise SystemExit(1)


def run(step, command, log, env=None, optional=False):
    with open(log, 'a', encoding='utf-8', errors='replace') as f:
        f.write('\n$ ' + ' '.join(command) + '\n')
        f.flush()
        # cwd: the output folder, so that relative paths never cross drives on Windows
        code = subprocess.run(command, stdout=f, stderr=subprocess.STDOUT, env=env,
                              cwd=os.path.dirname(log)).returncode
    if code and not optional:
        fail(f'a etapa "{step}" falhou (código {code}). Detalhes em {log}')
    return code == 0


def find_game(path):
    path = os.path.abspath(os.path.expanduser(path.strip().strip('"\'')))
    missing = [n for n in NEEDED if not os.path.exists(os.path.join(path, n))]
    if missing:
        fail(f'"{path}" não é a pasta do jogo: falta {", ".join(missing)}')
    return path


def main():
    ap = argparse.ArgumentParser(description='Monta a pasta do cartão SD do Injustice.')
    ap.add_argument('--game', help='pasta com os arquivos extraídos do jogo (default.xex, Asset, ...)')
    ap.add_argument('--out', default=os.path.join(HERE, 'sd'))
    ap.add_argument('--bin', default=os.path.join(HERE, 'bin', OS), help='pasta dos programas auxiliares')
    ap.add_argument('--data', default=os.path.join(HERE, 'data'), help='injustice.nro, injustice.toml, o patch')
    ap.add_argument('--scripts', default=os.path.join(HERE, 'scripts'))
    ap.add_argument('--jobs', type=int, default=max(1, min(60, (os.cpu_count() or 4) - 1)))
    ap.add_argument('--no-copy', action='store_true', help='não copiar os arquivos do jogo para a pasta do SD')
    a = ap.parse_args()

    game = find_game(a.game or input('Arraste aqui a pasta do jogo extraído e aperte Enter:\n> '))
    bin_dir, data, scripts = (os.path.abspath(p) for p in (a.bin, a.data, a.scripts))
    scan_tool, recomp, cross, zstd, uam = (os.path.join(bin_dir, n + EXE)
                                           for n in ('ue3_shader_scan', 'XenosRecomp', 'spirv-cross', 'zstd', 'uam'))
    variants = os.path.join(data, 'variants.txt')
    for f in (scan_tool, recomp, cross, zstd, uam, variants, os.path.join(data, 'injustice.nro'), os.path.join(data, 'injustice.toml'),
              os.path.join(data, 'shaders.patch'), os.path.join(data, 'shader_common.h')):
        if not os.path.isfile(f):
            fail(f'falta {f}: o pacote do setup está incompleto')

    if OS == 'windows':
        get_dxc(bin_dir)
    out = os.path.abspath(a.out)
    target = os.path.join(out, 'switch', 'injustice-nx')
    work = os.path.join(out, 'work')
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work)
    os.makedirs(target, exist_ok=True)
    log = os.path.join(out, 'setup.log')
    open(log, 'w').close()
    dump, early, spirv, shaders = (os.path.join(work, n) for n in ('dump', 'hlsl', 'spirv', 'shaders'))
    for d in (dump, early, spirv, shaders):
        os.makedirs(d)
    env = dict(os.environ)
    env['ZSTD'] = zstd
    for key in ('PATH', 'DYLD_LIBRARY_PATH', 'LD_LIBRARY_PATH'):
        env[key] = bin_dir + (os.pathsep + env[key] if env.get(key) else '')
    py = [sys.executable, '-I', '-c',
          'import runpy, sys; sys.path.insert(0, sys.argv[1]); sys.argv = sys.argv[2:]; '
          'runpy.run_path(sys.argv[0], run_name="__main__")', scripts]

    def script(name, *args):
        return py + [os.path.join(scripts, name)] + list(args)

    start = time.time()

    def say(text):
        print(f'[{int(time.time() - start) // 60:02}:{int(time.time() - start) % 60:02}] {text}', flush=True)

    say('1/7 Lendo os shaders do jogo...')
    run('extrair shaders', [scan_tool, dump, os.path.join(game, 'default.xex'), os.path.join(game, 'Asset')], log, env)
    run('completar shaders', script('injustice_shader_patch.py', 'apply', dump, os.path.join(data, 'shaders.patch')), log)

    common = os.path.join(data, 'shader_common.h')
    say('2/7 Preparando os shaders...')
    e = dict(env, BANJO_HLSL_DUMP_ONLY='1')
    run('gerar HLSL', [recomp, dump, os.path.join(work, 'pass1.cpp'), common, early], log, e)
    run('ajustar HLSL', script('renut_early_alpha.py', early, '--jobs', str(a.jobs)), log, env)

    say('3/7 Compilando os shaders (a etapa mais demorada)...')
    e = dict(env, BANJO_HLSL_OVERRIDE=early, BANJO_DEKO3D_SPIRV_DIR=spirv)
    run('compilar SPIR-V', [recomp, dump, os.path.join(work, 'cache.cpp'), common], log, e)

    shutil.rmtree(early)
    say('4/7 Convertendo para o Switch...')
    run('converter GLSL', script('injustice_setup_glsl.py', '--spirv', spirv, '--out', shaders, '--cross', cross,
                                 '--jobs', str(a.jobs)), log, env)
    shutil.rmtree(spirv)
    shutil.rmtree(os.path.join(shaders, 'vk'))
    run('otimizar GLSL', script('deko3d_glsl_opt.py', '--in', os.path.join(shaders, 'glsl'),
                                '--out', os.path.join(shaders, 'glsl_opt')), log, env)

    say('5/7 Empacotando...')
    package = os.path.join(work, 'package')
    run('empacotar', script('deko3d_shader_package.py', '--glsl', os.path.join(shaders, 'glsl_opt'), '--out', package),
        log, env)
    shutil.copyfile(os.path.join(package, 'deko3d_glsl.bin'), os.path.join(target, 'deko3d_glsl.bin'))

    say('6/7 Compilando o cache do console (evita travadas)...')
    cache = os.path.join(target, 'deko3d_shaders.bin')
    # optional: without the cache the game works, the console compiles each shader the first time it draws with it
    if not run('compilar o cache', script('injustice_variant_cache.py', '--variants', variants, '--glsl',
                                          os.path.join(shaders, 'glsl_opt'), '--uam', uam, '--out', cache,
                                          '--jobs', str(a.jobs)), log, env, optional=True):
        print(f'AVISO: não consegui compilar o cache; o jogo funciona, mas trava mais no começo. Detalhes em {log}')
    # an index left by an older cache: the console makes a new one
    if os.path.isfile(cache + '.idx'):
        os.remove(cache + '.idx')

    say('7/7 Montando a pasta do cartão SD...')
    for n in ('injustice.nro', 'injustice.toml'):
        shutil.copyfile(os.path.join(data, n), os.path.join(target, n))
    if not a.no_copy:
        shutil.copytree(game, os.path.join(target, 'game'), dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns('$SystemUpdate'))
    shutil.rmtree(work, ignore_errors=True)
    say('Pronto!')
    print(f'\nCopie a pasta "{os.path.join(out, "switch")}" para a raiz do cartão SD.')


if __name__ == '__main__':
    main()
