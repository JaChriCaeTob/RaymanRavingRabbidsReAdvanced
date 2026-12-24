# Rayman: Raving Rabbids — GBARecomp port

Experimental native PC recompilation of **Rayman: Raving Rabbids (Europe)
(En,Fr,De,Es,It,Nl)** for the Game Boy Advance, built on the
[GBARecomp](https://github.com/mstan/gbarecomp) static-recompilation framework.

The original ROM and any GBA BIOS image are not included. The build uses the
HLE BIOS implementation, so no BIOS dump is required to run the default build.

## Inputs

- ROM: `Rayman - Raving Rabbids (Europe) (En,Fr,De,Es,It,Nl).gba`
- SHA-1: `78e51cb33f52ebd17383faf0f153d91e677dcac9`
- MD5: `9630eae3565e47174448d3380850c7a9`
- Game code: `BQ3P`, title `RAYMAN4`, maker `41`
- Save hardware: EEPROM (`EEPROM_V124` signature in ROM)

## Current status

Milestone 1: boot and run natively on PC (working; hardening pending).

- [x] Generate initial recompiled C++ from the stock ROM with GBARecomp CLI 0.4.1
- [x] Identify ROM metadata and save hardware
- [x] Build a playable host executable (HLE profile)
- [x] Verify cold boot, title screen, menus and intro scene with input-script runs
- [ ] Replace runtime self-heal gaps with static `[[extra_func]]` / config entries
- [ ] Verify and harden EEPROM saving

### Local engine fixes required so far

- `gbarecomp/src/runtime/bios_hle.cpp`: in BIOS-free native mode, decline
  `Halt` / `IntrWait` / `VBlankIntrWait` SWIs so they enter the SVC vector and
  are serviced by the firmware-interrupt HLE (`bios_interrupt_hle.cpp`).
- `gbarecomp/CMakeLists.txt`: bake the absolute engine source path into
  `GBARECOMP_SRC_DIR` so runtime self-heal compilation finds the shim headers.
- Bundled TinyCC is staged under `build/overlay_toolchain/tcc` via
  `gbarecomp/tools/fetch_tcc.ps1`; `build/overlay_toolchain/include` must also
  contain `overlay_abi.h` (copied from the engine).
- `logs/` contains captured boot, menu and self-heal logs plus frame dumps.

## Layout

- `src/main.cpp` — title configuration for the shared GBARecomp runtime
- `game.toml` — ROM identity, recompilation and runtime configuration
- `gbarecomp/` — pinned shared engine checkout (submodule)
- `recomp-ui/` — pinned shared launcher UI checkout (submodule)
- `tools/` — local helper scripts
- `logs/` — captured build and run logs while bringing the port up

## Building

The engine plus launcher produce the executable. From this directory, with
MSYS2 MinGW64 GCC, Ninja, Python 3.11+ and CMake:

```powershell
python gbarecomp/tools/build_game.py `
  --project-root . --target RaymanRavingRabbidsRecomp `
  --rom "../Rayman - Raving Rabbids (Europe) (En,Fr,De,Es,It,Nl).gba" `
  --build-dir build --jobs 4
```

The default `quick` profile enables development checks; pass
`--profile release` for an optimized build. No `--bios` is needed for the
default HLE build.
