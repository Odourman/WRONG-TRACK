# Known limitations and review gates

- The ROM has not yet been played by a human or on physical Atari hardware.
- The automated Stella capture is intended to demonstrate ordinary controls, audio, repeated play, and video timing. It cannot establish that the game is enjoyable for a person over a long session.
- Gopher2600 0.57.2 HEADLESS identifies the F6 image and starts game mode, but its current stepped screenshots are incomplete/black. It is used only for mapper/start-path smoke checks; visual review must use the Stella capture frames.
- The title is a compact 3x5 playfield word and the scoreboard is four decimal digits, which is deliberately sparse to fit the Atari display kernel.
- High score persists only until console reset because the Atari 2600 has no battery-backed RAM in this cartridge.
- The 8-bit route sequence and fixed initial route cadence are small and can repeat. The locomotive speed increases in later rounds, but human balance review is needed.
- Wagon attachment uses the P1 sprite and horizontal motion registers; the precise visible gap between locomotive and wagon needs review in the actual Stella footage.
- The game uses one primary sound channel. Sound effects are brief register-driven cues, without music.
- No physical console, human player, or independent external verifier was available during this run.
- PAL development is paused; no PAL ROM is built or delivered by this work.
