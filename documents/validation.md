# Validation

Programs from outside that were tried, and what was seen.

All 11 games start, and can be played : Astro Command, Baseball, Big Sports 12, Battle Vader, Elevator Panic, Galaxian, Kikori no Yosaku, Monster Block, Monster Mansion, New Baseball and Pakpak Monster. That was seen in pictures of them after a minute of random presses. They haven't been played by a person, or compared with a real console.

On 25th December 2026, when the shared parts were replaced, each was run for 3,000 frames (50 seconds) before and after, 4 times, with different random presses, and so was the sample, `hello`. **The RAM, the registers, the number of cycles run and the picture were the same in all 48 runs.** The Windows version, run under Wine, was the same as the Linux one in the 4 that were tried.

Each of the 11 is the same after being disassembled by `cvdis` and assembled again by `cvasm`.

## Against PD777, and the designer's videos

On 26th December 2026.

- **Pictures** : the 11 games were run here and in PD777 (its libretro core, `27a1daa`), and looked at side by side after 150, 600, 1,200 and 2,400 frames. The shapes are the same, and in the same places.
- **Speed** : in Tetsuji Oguchi's video of Battle Vader, the row of invaders moves once a second. It does here too. In PD777's libretro core it moves about four times a second, so games there run too fast.
- **Colours** : in four of the videos (Battle Vader, Big Sports 12, Pakpak Monster and Yosaku) each thing has the same colour as here, but stronger : yellow for our orange, red for our pink, cyan for our teal. See `limits.md`.
