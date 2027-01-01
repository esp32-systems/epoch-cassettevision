# Changes

Newest first.

## 1st January 2027 : version 1.5

- **Ctrl-F11 opens the menu**, and closes it. It was Print Screen, which Windows and Linux use for a picture of the screen. Print Screen is now an ordinary key.
- **The Windows and Linux downloads have `control.py`**, which works the emulator from a script or the command line. It needs Python 3. `control.md` has its commands.
- `install.md` explains the launcher, which keeps several emulators on the board.

## 1st January 2027 : version 1.4

- **On the SD card, everything but the ROMs is in `/software/epoch-cassettevision`**, which was `/epoch-cassettevision`. Move yours, or it won't find them. That is the games, the disks, and the settings. The ROMs stay in `/systems/roms/epoch-cassettevision`.
- **The function keys are the computer's own again** : of those that controlled the emulator only Ctrl-F12 (turbo) is left, and the rest is in the menu (Print Screen).
- **On the PC, a file is started by its name by itself**, as the last thing on the line. `-start` is for one on the storage. `usage.md` has them.
- The parts that the emulators have in common are in one place, https://github.com/esp32-systems/components, as `source/shared`. Nothing is different to use. A `git clone` needs `--recurse-submodules`, or the first `make` fetches it.

## 29th December 2026 : version 1.3

- **A quick tap of Scroll Lock always stops it for the debugger**, and quick taps of the debugger's own keys work too. One that was let go before the debugger looked was missed.
- **On the SD card, everything is in `/epoch-cassettevision`.** It was `/cassvision`. Move yours, or it won't find them.
- **The menu's lists start in `/epoch-cassettevision`**, if it is there and nothing has been chosen yet, and not at the top of the card. The cartridges are looked for in `carts` in it, not in `/carts`.
- **The lists of files show everything.** What can't be used here is grey, after the rest.

## 28th December 2026 : version 1.2

- **Shift-Pause goes to the launcher's menu**, and so does Ctrl-Alt-AltGr with Shift, on a board that has the launcher.
- **The debugger shows memory as separate bytes**, not run together.
- **`control.py` is the same in every one of these emulators.** What is only for this one is in `machine.py`, beside it. All the commands are in `documents/control.md`. Some have changed : `hold` is `joy`, as `joy up:10`, `run` takes its frames in decimal. It can `try` a file from the PC, and `shot` takes PNG or PPM.
- **The debugger's keys are the same in every one of these emulators.** Up and Down move its memory, and Escape runs it. They are all in `documents/usage.md`.
- **The debugger's cycles are those since the frame began**, in decimal.

## 26th December 2026 : version 1.1

- **Compared with PD777 and the designer's videos** : the pictures are the same as PD777's, and the speed the same as the videos'.
- **The board's green LED flashes while something loads.**
- **The menu doesn't flash** as the selection moves : only the rows that changed are drawn.
- **In a list of files, a letter goes to the first name that starts with it**, and again to the next.
- **The debugger's disassembly is in lower case**, but for its hex numbers.

## 25th December 2026 : version 1.0

- **Version 1.0 is released.**

## 25th December 2026 : the games

Epoch's 11 games are included, by the owner's decision, in `disks/carts` and in each download.

## 25th December 2026 : the reference design

It now follows `common/reference.md`. No game's memory or picture changed (`../validation.md`).

- **The repository's first commit.** It had no games, manuals or papers in it.
- **Layout** : `source/cassvision` is the application, and `disks/` the PC's storage. What each cartridge needs beside its ROM is in `source/carts`, and the tools are built into `build/tools`.
- **The shared parts** (common, display, USB, HID, keyboard, sound, storage, network, the build and the runtime) are the X16's.
- **The `console` component** is new : the machine's speed, its controls, its picture and its cartridges, which were in the application.
- **The menu** is new, on Print Screen or F12, and looks like the others'. It opens at the list of cartridges when none is in. Escape no longer leaves a game.
- **The debugger** is on Scroll Lock, instead of being turned on by the Windows key and stopped with F6.
- **Ctrl-F12** is turbo, and Ctrl-Escape resets.
- **Options** : `-fields` is `-frames`, `-shot` is `-screenshot` (a PPM file, not BMP), and `-fast` is `-speed 0`. `-start`, `-random` and `-dump` are new.
- **`control.py`** : `run <file>` is `play`, and `run` runs some frames. `load` is `cart`, `press` and `hold` are both `hold`, `slide` is `course`, `ram` is `peek`, and `setreg` is `regs a1=12`. Addresses are always in hex. Several commands can't be given at once. New ones are `key`, `menu`, `speed`, `bench` and `cores`.
- **A frame that is late** is run but not drawn.
