# ROM Development IV design record

## Bank model

`GameState` is the screen state; `Level` is progression; `Bank` is the selected cartridge bank. Frame dispatch derives the physical bank each frame:

| Screen | Level | F6 bank |
| --- | --- | --- |
| Title (`GameState=0`) | any | 3 |
| Active (`GameState=1`) | 1, 3, 5, 7, 9 | 0 |
| Active (`GameState=1`) | 2, 4, 6, 8 | 1 |
| Game Over (`GameState=2`) | any | 2 |

Level progression no longer increments the physical bank. Active play cannot enter banks 2 or 3. Level 9 remains active on bank 0 after the cap.

## Sprite work

The existing hybrid TIA kernel stays in place. The horizontal player mask now forms an asymmetric side profile with cab, boiler, chimney and wheel row; the vertical mask is a top-down locomotive. The wagon uses a six-row box-car profile with roof/body/underframe/wheel marks. Horizontal P0 multi-copy mode was removed; this removes the duplicate locomotive that appeared in longplay. The two additional wagons remain missile-rendered where the existing kernel requires that fallback. The maps, banks, TIA collision logic and raster structure were not changed for the sprite update.

## Agents and balance evidence

All seven agents use seed `20261130` and 20,000 emulated frames. The cautious agent selects safe routes. Expert and strategic agents take different proportions of risk routes when they have spare lives. Aggressive, novice, random and adversarial profiles have independent route/late-turn patterns. See `tests/AGENT_PROFILES.md` and the gzipped per-frame traces. The risk route gained measurable score at a measurable life cost; no gameplay scoring constants were changed.

## Constraints

Only two map topologies are present. Levels vary gate timing/palettes and continue to level 9, but they do not represent nine unique rail graphs. No on-console human test or physical Atari test was available in this environment. Emulator output was reviewed from Gopher2600 screenshots and Stella frames; this is not a substitute for MAIN's product review.
