<p align="center">
  <img src="assets/banner.jpg" alt="Injustice: Gods Among Us" width="720">
</p>

<h1 align="center">Injustice: Gods Among Us — Nintendo Switch (deko3d) 🇧🇷</h1>

<p align="center"><a href="README.md">Português</a> · <b>English</b></p>

<p align="center">Unofficial port, made in Brazil, of <b>Injustice: Gods Among Us — Ultimate Edition (Xbox 360, Title ID <code>57520829</code>)</b>, running natively on Nintendo Switch through static recompilation with <b>ReXGlue</b> and <b>reNut's deko3d renderer</b> (<code>injustice.nro</code>), built with LTO and PGO.</p>

> [!IMPORTANT]
> **You need your own copy of the game.** The port ships no game files: the shaders are assembled on your computer from your copy. The release package includes `injustice.nro`, which contains the game's code recompiled for the Switch, and `shaders.patch`, with small pieces of shaders that are not in the game files.

> [!NOTE]
> **Tested on macOS, not on Windows:** the `setup` ran end to end on macOS (27 min, 7 steps, no errors) and produced a `deko3d_glsl.bin` identical to the one already tested on the Switch. The Windows `.exe` files were cross-compiled on macOS (zig) and **have not run on Windows yet**.

> [!WARNING]
> ## 🐞 Known bugs in version 0.0.5
> Tested so far on **Ryujinx (macOS)** and on a **real Nintendo Switch**. These are the problems seen on the Switch today:
>
> | | Bug | What it looks like |
> |---|---|---|
> | 🖼️ | **Objects drawn in front of what should be in front of them, on some maps** | The water and the radio sign were fixed in 0.0.4, but some scenery objects still show in front of others (for example, the Arkham cell). |
> | ⏱️ | **Stutters in the first seconds of the game and at other moments** | The start (≈10 s) runs at ~28–40 fps with frames of 2 to 5 s. The menu and logo stutters were fixed in 0.0.2. |
> | ⚫ | **Black characters and scenery pieces** | After the super move, chunks of debris show up fully black. On the victory screen the character can turn black and then vanish. |
>
> Details and how to help: [Known issues](#known-issues).

> [!NOTE]
> The setup tool's messages are in Portuguese. This page explains each of them.

---

## Table of Contents

1. [Required game version](#required-game-version)
2. [What you need](#what-you-need)
3. [How to install](#how-to-install)
4. [Setup package and checksums](#setup-package-and-checksums)
5. [How to launch](#how-to-launch)
6. [Controls](#controls)
7. [In-game menu](#in-game-menu)
8. [Settings](#settings)
9. [Performance](#performance)
10. [Known issues](#known-issues)
11. [How it works](#how-it-works)
12. [Version history](#version-history)
13. [Credits](#credits)
14. [Legal notice](#legal-notice)
15. [License](#license)

---

## Required game version

> [!IMPORTANT]
> The port was made for **one specific executable**. Another version, region or platform has different addresses and **will not work**.

| Item | Value |
|---|---|
| Game | *Injustice: Gods Among Us — Ultimate Edition* |
| Platform | **Xbox 360**, disc version |
| Title ID | `57520829` |
| Original executable | `DCFGame-Retail.pe` (XDK `2.0.21250`) |
| Title Update | **not needed** (the port uses the disc's executable) |

**Not supported:** the PlayStation 3, Wii U, PC and mobile versions.

### Check your `default.xex`

| File | Size | SHA-256 |
|---|---|---|
| `default.xex` | 31,936,512 bytes (30.46 MiB) | `d27ddc5eb709af606b5e046f70a314bda68cdabdd0b46cccf0bff930fc946090` |

MD5: `7addca2fb32975a7ed0e946493d48356`

```powershell
# Windows (PowerShell)
Get-FileHash .\default.xex -Algorithm SHA256
```

```bash
# macOS
shasum -a 256 default.xex
# Linux
sha256sum default.xex
```

If the result differs, your copy is not the one the port was made from.

---

## What you need

- A Nintendo Switch with **Atmosphère** (custom firmware).
- Your copy of *Injustice: Gods Among Us* for Xbox 360, **already extracted** to a folder. If you have an ISO image, extract it first (for example with `extract-xiso`).
- A computer with **Windows 10 or 11 (64-bit)**, **Python 3**, about **12 GB free** (3 GB for the shaders and 8 GB for the game copy) and some time. The package ships the helper programs for Windows only.
- Internet on the first run: the `setup` downloads Microsoft's shader compiler (31 MB).
- An **exFAT** SD card with about **9 GB free**. FAT32 will not do: the game has files larger than 4 GB.

The game folder needs at least this:

```
GameFolder/
├── default.xex
├── Asset/
├── Config/
├── Localization/
├── Movies/
└── Sounds/
```

---

## How to install

1. Download `injustice-nx-0.0.5.zip` from the [releases page](https://github.com/FelipheStival/injustice-nx/releases) and extract it to a folder. Do not use the "Source code" button: it has neither the programs nor `injustice.nro`.
2. Open `setup.bat` (or run `python setup.py` in a terminal).
3. Drag the game folder onto the window and press **Enter**.
4. Wait for the 7 steps to finish:

   | Step | What the window says (Portuguese) | Meaning |
   |---|---|---|
   | 1/7 | Lendo os shaders do jogo | Reading the game's shaders |
   | 2/7 | Preparando os shaders | Preparing the shaders |
   | 3/7 | Compilando os shaders | Compiling the shaders (the slowest step) |
   | 4/7 | Convertendo para o Switch | Converting for the Switch |
   | 5/7 | Empacotando | Packaging |
   | 6/7 | Compilando o cache do console | Compiling the console's cache (avoids stutter) |
   | 7/7 | Montando a pasta do cartão SD | Building the SD card folder |

5. Copy the `sd/switch` folder to the **root of the SD card**.

The `setup` reads the shaders from your files (11,653 in total), converts them for the Switch and builds this:

```
sdmc:/switch/injustice-nx/
├── injustice.nro        <- the port
├── injustice.toml       <- settings
├── deko3d_glsl.bin      <- shaders, generated on your computer
├── deko3d_shaders.bin   <- precompiled cache, generated on your computer
└── game/                <- copy of your game files (~7.6 GB)
    ├── default.xex
    ├── Asset/
    └── ...
```

After playing, the console creates in the same folder:

- `user/` with your save data;
- `logs/` with the logs, useful for bug reports;
- newly compiled shaders, appended to `deko3d_shaders.bin`.

> [!TIP]
> When updating the port, merge the folders and replace the files. Do not delete the `user/` folder.

### If something goes wrong

The window shows which step failed, and the details are in `sd/setup.log`.

| Message (Portuguese) | What to do |
|---|---|
| `não é a pasta do jogo` | Pick the folder that has `default.xex` and `Asset/`. |
| `não consegui baixar` | Check your internet and run the `setup` again. |
| `o pacote do setup está incompleto` | Extract the whole package again. |

### Command-line options

```powershell
python setup.py --game D:\Injustice --out D:\output
```

| Option | What it does |
|---|---|
| `--game` | Extracted game folder (without it, the `setup` asks). |
| `--out` | Where to build the SD card folder (default: `sd`, next to `setup.py`). |
| `--no-copy` | Do not copy the game files; useful to update only the port. |
| `--jobs` | How many parallel processes to use. |

---

## Setup package and checksums

```
setup/
├── setup.bat       <- open this
├── setup.py
├── bin/windows/    <- programs that extract and convert the shaders
├── data/           <- injustice.nro, injustice.toml and shader complements
└── scripts/        <- conversion steps
```

The `setup` **does not build the port**: `injustice.nro` comes ready in `data/`. Your computer generates the shaders and the SD card folder.

| File | Size | SHA-256 |
|---|---|---|
| `data/injustice.nro` | 199,160,300 bytes | `de503b3081763be00c75cb311b11cb58198818aa3dcc66ee142bc9a665d2dd30` |
| `data/injustice.toml` | 461 bytes | `0a37364264b015d0384f774472b898c34017aa7f761ca4a609a30660e2cf70ff` |
| `bin/windows/XenosRecomp.exe` | 1,398,272 bytes | `70db961152b8f9f2949089e8bd4455f6fb78c3d939fa2c67a856ff8e010dc021` |
| `bin/windows/ue3_shader_scan.exe` | 308,736 bytes | `b9be583579f12c678fdac4a5938df7b885a581b932806d7dff082e65544305d4` |
| `bin/windows/spirv-cross.exe` | 3,359,744 bytes | `e2192e7c4d581d0d7284e6e94a0e4a3a7ed08497c838398ed7e1234ddb68a0f5` |
| `bin/windows/zstd.exe` | 888,320 bytes | `945c0730da9469d4c62f026aecb761adb6be37553031a454567e5db745ccc491` |
| `bin/windows/uam.exe` | 2,447,872 bytes | `a2d754dae2ef460c55b3becce0c78e7ee26b32d7598007a0f37c83e8a1bc4a05` |

---

## How to launch

> [!IMPORTANT]
> **Applet mode does not work** (opening the Homebrew Menu from the Album): the game loads about 900 MB at once when a story chapter starts and needs the full 4 GB of memory.

1. On the Switch home menu, pick an installed game.
2. Hold **R** while launching it, to enter the Homebrew Menu in **application mode**.
3. Pick **Injustice**.

> [!TIP]
> For a first test, prefer **Battles** (a straight fight): it is the lightest on memory.

---

## Controls

Buttons follow the **position** on an Xbox 360 controller, and the icons shown in the game are the Xbox ones.

| Switch | Xbox 360 button |
|---|---|
| Left stick / D-pad | Left stick / D-pad |
| `B` (bottom) | `A` |
| `A` (right) | `B` |
| `Y` (left) | `X` |
| `X` (top) | `Y` |
| `L` / `R` | `LB` / `RB` |
| `ZL` / `ZR` | `LT` / `RT` |
| `+` | `Start` |
| `−` | `Back` |

To make the buttons follow the **letter** (the Switch `A` acting as `A`), add this to `injustice.toml`:

```toml
input_xbox_layout = false
```

---

## In-game menu

Press both sticks together (**L3 + R3**) to open the menu while playing. `+` closes it.

| Control | What it does |
|---|---|
| Up / Down | Choose a row |
| Left / Right | Change the value |
| `L` / `R` | Switch tabs |
| `+` | Close the menu |

The rows that matter most (their names follow the console's language; the last two port fixes are only in Portuguese):

| Row | What it is for |
|---|---|
| **Handheld / TV resolution** | Size of the 3D picture (handheld goes down to 640x360). Lower is faster; HUD and text stay sharp. |
| **Dynamic handheld / TV resolution** | The resolution drops by itself while the GPU is busy. |
| **Frame rate limit** | 30 to 60 fps, the game's own, or no limit. |
| **Anti-aliasing** and **Upscaling** | Edge smoothing, and how a smaller picture is scaled to the screen. |
| **Brightness** | Lightens or darkens the mid tones. |
| **Profundidade tardia** (late depth) | Keep it **Ligada** (on): it stops water, signs and lights from drawing over the characters. |
| **Mapa de movimento** (motion map) | Keep it **Desligado** (off): on, the screen turns black in super moves. |
| **Menu buttons** | Changes the shortcut that opens the menu. |

Changes are saved to `injustice.toml`; rows marked `*` apply after restarting the game. If your `injustice.toml` comes from an older version and lacks the line below, the shortcut is **A + B + X + Y + L + R**. To use L3 + R3, add:

```toml
input_menu_combo = "LSTICK+RSTICK"
```

### Frame capture (to report picture bugs)

It is **off** by default. To turn it on, change in `injustice.toml`:

```toml
s4ep2_frame_capture = true
s4ep2_capture_combo = true
```

After restarting the game, `L` + `R` together save the next frame to the `captures/` folder next to `injustice.nro`. The captured frame is slow and the files are large; set it back to `false` afterwards.

---

## Settings

`injustice.toml` comes already tuned. The keys that matter most:

| Key | What it does |
|---|---|
| `input_xbox_layout` | `true` (default): buttons by position. `false`: by letter. |
| `log_level` | How much the port writes to `logs/`. Defaults to `info`. |
| `renut_memory_report` | Interval, in seconds, of the memory report in the log. Useful for crash reports. |
| `injustice_wmv_ffmpeg` | `1` (default): the movies (logos, menu background, cutscenes) are decoded by FFmpeg. `0`: the game's own decoder (slow; it freezes the menu ~12 s at every loop of the video). |
| `skip_movies` | Comma-separated name parts (e.g. `"MainMenuMovie,OpeningLogos"`): those movies are not opened. Empty by default. |
| `renut_record_after_swap` | `true` (default): the renderer reads a frame's draws only after the game has finished building it. Prevents the coloured polygons while scenery is destroyed. |

---

## Performance

| Where | Result |
|---|---|
| Ryujinx (macOS) | **60 FPS** in the intro, menus, story and one fight (Batman vs Doomsday). |
| Real Nintendo Switch | Under test. See the [unexpected stutters](#️-unexpected-stutters). |

The known risk on the Switch is memory.

---

## Known issues

> [!WARNING]
> **0.0.5** is still a test version. The problems below show up today on a real Switch.

### ✅ Fixed in 0.0.5

- **Black screen in super moves**, with Batman's car in a flat colour. The port now leaves out the game's motion vector pass, which erased the scene. The price: **no motion blur**.
- **White smoke** that covered parts of the screen after explosions and hits.

### 🖼️ Objects drawn in front of what should be in front of them

**Fixed in 0.0.4:** the game clears the depth right after the opaque objects and only then draws the water, signs and lights. Those effects showed over the characters. The clear now waits for the next opaque draw (`inj_defer_depth_clear`, on by default and in the in-game menu).

**Still happens** on some maps, with opaque objects (for example a steel structure in front of a column in the Arkham cell). **Cause not investigated yet.** Note the map when reporting.

### ⏱️ Stutters in the first seconds of the game and at other moments

**Fixed in 0.0.2:** the menu's animated background froze the game for ~12 s at every loop (37 s) and the logos stalled it for several seconds. The cause was the original video decoder, which runs as game code on the CPU. FFmpeg now decodes the movies: the menu holds 60 fps.

**Still happening:** the first ~10 s after the game opens run at ~28–40 fps with frames of 2 to 5 s. **Cause not investigated yet.** The cutscenes (`DC*.wmv`) take the same FFmpeg path but have **not been tested** on the Switch yet.

### ⚫ Black characters and scenery pieces

After the super move, large chunks of debris show up fully black. On the victory screen the character can turn black and then invisible. **Cause not investigated yet.** The logs show no texture-memory warning.

> [!TIP]
> **How to help:** if you hit one of these bugs, note the **map**, the **character** and the **moment**, and open an [issue](https://github.com/FelipheStival/injustice-nx/issues) with the `logs/` folder and the `rex_crash.log` file (if there is one). A photo or video of the screen helps a lot.

### Other points

- The `setup` already compiles part of the shaders on your computer. The rest are compiled by the console the first time they appear, with short stutters, and are saved to the SD card.
- Memory: a story chapter loads about 900 MB at once.

---

## How it works

1. ReXGlue's code generator converts the Xbox 360 PowerPC executable into C++.
2. Optimisation passes rewrite that C++ (registers into locals, redundant writes removed).
3. The reNut renderer's hooks replace the game's Direct3D calls with deko3d.
4. The game's shaders (11,653, read from the `.xxx` packages, which use LZO1X compression) are translated to the Switch's format.
5. devkitA64 compiles everything to ARM64, with LTO and PGO trained on the game itself.

---

## Version history

| Version | What changed |
|---|---|
| **0.0.5** | Fixed: **black screen in super moves** (at the price of motion blur) and **white smoke** after explosions and hits. `setup` compiles 1,085 more shader variants. See [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.4** | Fixed: translucent effects (Atlantis water, Gotham radio sign and light) drew over the characters. New in-game menu (L3+R3) with lower handheld resolutions; the icon is now the Ultimate Edition cover. See [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.3** | The `injustice.nro` icon in the Switch menu is now the *Injustice: Gods Among Us* cover. Nothing changed in the game. See [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.2** | Fixed the **colourful shaders** while scenery is destroyed (the renderer waits for the game to finish the frame) and the **menu and logo stutters** (movies through FFmpeg). The game log is streamed over the network by `nxlink -s`. New bugs listed: black characters and debris. See [`CHANGELOG.md`](CHANGELOG.md). |
| **0.0.1** | First version: runs on Ryujinx (intro, menus, story and fight) and on a real Switch (with the bugs listed above). A 7-step `setup` that extracts and converts the shaders. See [`CHANGELOG.md`](CHANGELOG.md). |

---

## Credits

This port only exists thanks to **reNut**. Thank you!

- [**reNut**](https://github.com/masterspike52/reNut), by masterspike52 and team: the Direct3D renderer.
- [**renut_nx_ultimate_base**](https://github.com/ChanseyIsTheBest/renut_nx_ultimate_base), by ChanseyIsTheBest: this port's base, with the deko3d renderer and the fixes collected from many ports.
- [**ReXGlue SDK**](https://github.com/rexglue/rexglue-sdk), by Tom Clay, with parts of [**Xenia**](https://xenia.jp): the static recompilation.
- [**XenosRecomp**](https://github.com/hedge-dev/XenosRecomp), by hedge-dev and contributors: the shader translation.
- [**nfsmw-nx**](https://github.com/StevensND/nfsmw-nx), by StevensND: the Switch layer and the PGO method.
- The **Chaves Kart** port ([chaves-kart-nx](https://github.com/FelipheStival/chaves-kart-nx)), which this port started from.
- **plume**, **deko3d**, **uam**, **libnx** and **devkitPro**.

The full list, with every port that contributed to the base, is in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

## Legal notice

Fan project, **free of charge**, not affiliated with or endorsed by Warner Bros. Interactive Entertainment, NetherRealm Studios, DC, Microsoft or Nintendo. All trademarks and characters belong to their owners. The image at the top is artwork from the original game.

Running homebrew requires custom firmware, and a modified console can be banned if used online. Use at your own risk.

---

## License

GPL-3.0 for the port's code ([`LICENSE`](LICENSE)). The SDK is BSD-3-Clause and XenosRecomp is MIT. reNut has no license file. See [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
