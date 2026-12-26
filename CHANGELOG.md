# Changelog

## 0.0.6 — 2026-12-26

### Fixed

- **Scenery drawn in front of the columns** (the statue and a steel truss in the Arkham cell). The game draws more depth-writing geometry after its depth clear, in the same frame; the held clear was released by those draws. It is now released only by a draw of a later frame (`inj_depth_clear_next_frame`, on by default).
- **Cutscenes at twice their speed** (character intros). The game asks for 30 fps there through its presentation interval, which the port stored and never used.

### Changed

- "Profundidade tardia" left the in-game menu: turned off it only brought the drawing errors back. `inj_defer_depth_clear` is still read from the toml.
- `setup` compiles 526 more shader variants (14,409 in all), found in the shader cache of a real Switch: fewer stutters the first time an effect shows.
- New PGO training run for the NRO.

Both fixes were checked on Ryujinx; this build has not run on a real Switch yet.

## 0.0.5 — 2026-12-21

### Fixed

- **Super moves turned the screen black, with flat yellow or green silhouettes** (the Batmobile). The super moves clear the scene colour and draw the motion vectors over it; in this port that erased the finished scene. The motion vector pass, its clear and its copy are now left out (`inj_no_velocity`, on by default; one row in the game menu), also when the pass has nothing to draw.
- **White smoke that grew over parts of the screen** after explosions and hits. At the end of a frame the game stamps the smoke particles into the main depth, and nothing cleared it before the next frame's scene: the scene was not drawn in the smoke's shape, the old picture stayed there and the light effects added to it frame after frame. The main depth is now cleared before each frame's first draw (`inj_clear_depth_start`), and the scene colour is filled with black so anything left undrawn stays dark (`inj_hole_fill`).
- **A depth clear let through too early** by draws that write only the stencil (light masks): only a draw that writes depth releases it now, and the stencil is cleared at once.

### Changed

- **No motion blur**: it is the price of the super move fix. "Mapa de movimento" in the game menu turns the pass back on, with the black screen in super moves.
- The release `injustice.toml` now sets `input_menu_combo = "LSTICK+RSTICK"`: the menu opens with L3 + R3, as announced in 0.0.4 (without the line it was A+B+X+Y+L+R). The READMEs describe the menu.
- The frame capture (L + R) is listed as off in the release `injustice.toml`; it only works with `s4ep2_frame_capture` and `s4ep2_capture_combo` set to `true`.
- `setup` compiles 1,085 more shader variants (13,883 in all), recorded on a real Switch: fewer stutters the first time an effect shows.

## 0.0.4 — 2026-12-21

### Fixed

- **Translucent effects drawn over the characters** (the water in Atlantis; the radio sign and the light in Gotham). The game clears the main depth and stencil right after its opaque pass and only then draws the shadow maps and the translucent effects, which tested against an empty depth and passed everywhere. The clear of the whole-screen depth target is now held until the next draw that writes depth or stencil (`inj_defer_depth_clear`, on by default; one row in the game menu). Found with the frame capture: the colour after the opaque pass had the Joker clean, the colour after the translucent draws had the sign over him.

### Added

- **In-game menu** (L3 + R3, `input_menu_combo`) with the handheld resolution row now down to 640x360, and the other settings of the menu.
- **Frame capture on L + R** (`s4ep2_frame_capture = true` and `s4ep2_capture_combo = true` in the toml): writes `captures/frame_NN_TTTs/` next to the NRO with every draw, targets, textures and the scan-out.
- The NRO icon is the *Ultimate Edition* cover.

### Tried and left out

- Not the cause of the overlap (tested on the Switch): the depth bias, the rectangle depth clamp, Zcull, depth compression, the EDRAM depth restore and inherit, the depth hand-over, leaving the shadow pass out.
- Skipping heavy shaders automatically and hiding effects did not help the speed and were removed.

### Known bugs

- Some opaque objects still draw in front of others on a few maps (a steel structure over a concrete column in the Arkham cell).
- Fights run at 34–46 fps and are GPU bound; the cost changes with the area of the map.
- Black debris after the super move; black character on the victory screen (unchanged).

## 0.0.3 — 2026-12-20

Only the icon changes; the game code is the same as 0.0.2.

### Changed

- The `injustice.nro` icon (Switch home menu) is now the *Injustice: Gods Among Us* cover, replacing a leftover icon from another port.

## 0.0.2 — 2026-12-20

Fixes the coloured shaders and the menu/logo stutters; the Switch NRO is rebuilt. Tested on a real Switch (logos and menu); the cutscenes were not.

### Fixed

- **Colourful / exploded shaders while scenery is destroyed.** The game fills its dynamic buffers (debris, particles, skinned vertices) *after* it queues the draw calls, up to the Swap, and the render thread was reading them half written. The render thread now takes a frame's draws only after the game queues the Swap (`renut_record_after_swap`, idea from mk9-nx), with a 500 ms watchdog (`renut_record_after_swap_watchdog_ms`). A first version let the watchdog fire ~80 times in 10 s; it is reset every time the thread makes progress. Result on the Switch: no coloured polygons.
- **Menu and logo stutters.** The menu's background (`MainMenuMovie.wmv`, 37.6 s, VC-1) froze the game ~12 s at every loop and the logos (`OpeningLogos.wmv`) stalled it for seconds. The stack profile showed the game's own WMV9 decoder and colour conversion running flat out in guest code. The movies are now decoded by FFmpeg through the same hook as Katamari / Culdcept (`injustice_wmv_ffmpeg`): the five functions of the XMedia WMV9 wrapper (`sub_83027890` GetData, `sub_83027B50` flush, `sub_83027BA8` destroy, `sub_83027C58` decode, `sub_83027CB8` get output), found by their layout and distances. VC-1 advanced profile (WVC1) is registered in the SDK's FFmpeg, B pictures are reordered by carrying each packet's pts, and the end of a stream is drained. Measured on the Switch: logos 433 frames and menu 1,120 frames with 0 failures, the menu at 60 fps (worst frame 20–125 ms, against freezes of 11–12.6 s).

### Changed / added

- The game log is sent to the PC by `nxlink -s` with no setting (`log_network` empty means the nxlink host, port 28771; `off` disables), through a buffer and a thread of its own so the game never waits for the network.
- `skip_movies` (comma list of name parts): those movies are not opened. `injustice_wmv_ffmpeg = 0` goes back to the game's decoder.
- `[black]` log lines for textures uploaded with an all-zero level; `stacks_profile.flag` (an empty file in `/switch/injustice-nx/`) turns the stack profiler on.

### Known bugs

- Black debris after the super move; on the victory screen the character can turn black and then invisible. The cause is not known; no texture-memory warning is in the logs.
- The first ~10 s after the game opens run at ~28–40 fps, with frames of 2–5 s.
- The cutscenes (`DC*.wmv`, WMV3 with B pictures) take the new FFmpeg path but were not played on the Switch.
- Wrong textures drawn over others on some maps (unchanged).

### Notes

- `std::thread::detach()` is not implemented on the Switch (`std::system_error: Function not implemented`): the first network-log version died at start because of it.
- The decoder's status table accepts codes -9..7; Katamari's "no more output" code 9 falls to E_FAIL here and made the player abort (the game then waited forever). The code that works is 2.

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
