# Using the Cassette Vision emulator

This emulates Epoch's Cassette Vision. It runs on the Olimex ESP32-P4-PC board, and on a PC with Linux or Windows.

`install.md` has how to install a ready made version. The console has no ROM of its own : a cartridge is all it needs (`roms.md`).

## Building it

For the PC it needs CMake, a C compiler, SDL3 and libcurl. For the board it needs PlatformIO.

```
make -C source/cassvision run          build it for the PC, and run it with disks/ as its storage
make -C source/cassvision emulator     only build it : build/cassvision
make -C source/cassvision upload       build it for the board, and send it over USB-C
make -C source/cassvision compile      only build that
```

Options go after `ARGS=`, in quotes : `make -C source/cassvision run ARGS="-speed 2"`.

## Starting

With no cartridge in, it starts with the list of them. Choose one, and press START (Return). Most games have several versions, which SELECT (Space) goes through first.

## Options

| Option | Does |
| --- | --- |
| `<file>` | Start this file, from anywhere on the PC. It can be before or after the options |
| `-start <file>` | Start one that is on the storage |
| `-cart <file>`, or `-load` | Put a cartridge in |
| `-speed <n>` | Run at n times the speed, 1 to 16. 0 or `max` is as fast as it will go |
| `-frames <n>` | Close after n frames (59.94 a second) |
| `-screenshot <file>` | Save the display, as a PPM file, when it closes |
| `-dump <file>` | Save the RAM and registers, when it closes |
| `-pressstart <n>` | Press START for 10 frames, from frame n |
| `-random <seed>` | Press the controls at random. The same seed is the same every time |
| `-control [port]` | Listen for `control.py` on TCP port 6565, or another |
| `-debug` | Start in the debugger, stopped |
| `-headless` | No window or sound |
| `-storage <dir>` | The storage directory, instead of the current one |

`build/cassvision --help` lists them all.

```
build/cassvision -cart disks/carts/galaxian.cvc
build/cassvision -headless -cart game.cvc -pressstart 60 -speed 0 -frames 600 -screenshot out.ppm
```

## Keys

| Key | Does |
| --- | --- |
| Ctrl-F11 | The menu |
| Scroll Lock | The debugger : stop, and run again |
| Ctrl-F12 | Turbo : as fast as it will go, and back to normal |
| Ctrl-Escape | Reset |
| Return, Space, Backspace | START, SELECT, AUX |
| 1 to 5 | The COURSE slide switch |

## Playing

Each cartridge is wired to the console's levers, buttons and dials in its own way. The menu shows how to play the one that is in.

| | Keyboard | Gamepad |
| --- | --- | --- |
| Player 1's lever | Left and Right, or A and D | 1 : the d-pad |
| PUSH 1, 2, 3, 4 | K, M, I, J | 1 : right, lower, upper, left buttons |
| Player 2's lever, PUSH 3 and 4 | | 2 : the d-pad, right and lower buttons |
| The dials | Up and Down, or the mouse | Up and down |
| The gun | The mouse, and its left button | |

In games that move in four directions, the d-pad and cursor keys do that with the PUSH buttons.

## The menu

Ctrl-F11 opens it over the game, which stops until it is closed. Up and Down choose, Left and Right change, Return does it, and Ctrl-F11 or Escape closes it. In the list Page Up and Page Down move faster, and Escape goes back. Gamepad 1 works it too : its lower button is Return and its right one Escape.

| Item | |
| --- | --- |
| Reset | |
| Cartridge | Choose one, or none. It is reset. At the bottom is which game it is |
| Course | The slide switch, 1 to 5 |
| Speed | Normal, 2, 4 or 8 times, or Turbo |

The settings are kept in `cassvision.cfg` (on the SD card, in `/software/epoch-cassettevision`).

## The debugger

Scroll Lock stops the chip and shows the debugger : the code from PC, in the order that it runs, the registers, and the RAM.

| Key | |
| --- | --- |
| F5, Escape, Scroll Lock | Run (until Scroll Lock or a breakpoint) |
| F7 | Step one instruction |
| F8 | Step over a JS |
| F9 | Set a breakpoint at the code address |
| F2 | Code address back to PC |
| F1 | Reset |
| 0-9, A-F | Type a code address ; with SHIFT or CTRL, the RAM's |
| Up, Down | The RAM, a row back or on |
| TAB (held) | Show the game |

## Controlling it from the PC

`source/scripts/control.py` controls the emulator from a PC while it runs : the board, over its USB-C cable, or with `-r` the PC version, if that was started with `-control`. In the Windows and Linux downloads it is beside the emulator, as `control.py`, and needs Python 3. It copies files, starts programs, presses keys, takes pictures, reads and changes memory, and measures the speed. [control.md](control.md) has all its commands, as `-h` does.

```
control.py try game.cvc   copy a cartridge to the SD card, and put it in
control.py joy start:10   press START for 10 frames
control.py shot           save the display, as shot.png
```

## The launcher

On a board with the launcher, which keeps several systems in its flash, **Shift-Pause goes to the launcher's menu**, and so does Ctrl-Alt-AltGr with Shift. The machine is stopped at once, as when the board is reset. Without the launcher it does nothing.
