# Changelog

## 0.0.1 — 2026-12-20

First public version. Runs on Ryujinx (macOS) and on a real Nintendo Switch, with the known bugs below.

### How the port got here

The port started on 2026-12-18 from the Chaves Kart port (same XDK 2.0.21250 and the same Unreal Engine 3 family), and these were the steps and dead ends:

- **Fibers.** The game uses XDK fibers. Without `CreateFiber`/`SwitchToFiber` mapped in the CRT table, the first switch crashed on a guest address `0xFFFFxxxx`.
- **Packages.** `Asset/*.xxx` are UE3 packages compressed with **LZO1X** (not LZX, as in Chaves). A new shader scanner reads them: 15,083 blocks, 11,275 unique shaders (the old scanner found 68).
- **Update drive.** Setting `update_data_root` made the game open packages from `UPDATE:\` and lose the TOC's sizes, so compressed packages were parsed as plain ones (out-of-memory spin). Left unset.
- **Black screen after the first frames.** Hooking the inner `Resolve` made nothing reach the screen; the public wrapper `82D08A60` is the one to hook. The opening cinematic rendered.
- **Flat colour after the chapter start.** `D3DVertexShader_Bind` had the Chaves 3-argument form; this XDK's is `(shader, flags, decl, strides, ps)`. The declaration was always null, so draws left no pixels. Fixed: logos, story and title card appeared.
- **Colour interpolators.** 1,224 shaders use `iColor2`/`oColor2`; XenosRecomp is built with `RENUT_INTERPOLATOR_COLOR2_4=1`. Result: 11,653 shaders, 0 failed.
- **Shaders created at run time.** 378 shaders the game builds while running are in no file; `shaders.patch` rebuilds them from the ones that are (446 in the final patch, checked byte for byte).
- **Shader cache.** The console would compile each shader at its first draw; the setup now compiles 12,798 variants on the PC (`deko3d_shaders.bin`).
- **PGO + LTO.** Two rounds of profile-guided optimisation trained on the game.

### Setup

- `setup.py` / `setup.bat`: 7 steps that read the shaders from your game copy, translate them (XenosRecomp, DXC, SPIRV-Cross, uam) and build the SD card folder.
- Windows helper programs built with zig: `ue3_shader_scan.exe` (LZO1X scanner), `XenosRecomp.exe`, `spirv-cross.exe`, `uam.exe`, `zstd.exe`.

### Validation

- `setup.py` ran end to end on macOS with the native equivalents of the Windows programs: 7 steps in 27 min, no errors; the `deko3d_glsl.bin` it produced is byte-identical to the one tested on the Switch. The Windows `.exe` files have not been run on Windows yet.

### Known bugs

- Wrong textures drawn over others on some maps.
- Unexpected stutters.
- Colourful shaders on screen while scenery is destroyed.
