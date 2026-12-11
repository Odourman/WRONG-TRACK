# WRONG TRACK! LAB VI – match replay supplement
Order 7634516853, base 100536ab12eb4c1a9069d66ff215dd23b3c2005f. Same GRID_CONTACT F6 NTSC ROM, 16384 B, SHA256 f5cc4a576f39e8fe5740b285bb0a4bb53b87b13def1e4d49f2a9484e8b3a3f68. No changes to ROM, rules or release status. PARTIAL_NATIVE_FEASIBILITY / PLAYABLE_RESEARCH_ROM / NO_PROMOTION.

## Results
Stella ran from power-on without RAM writes, state loading or patches. Frame numbers here count debugger frame commands including the initial partial frame. Gopher log indices start at zero. Neutral means trains moved automatically with no directional input.

* 1P neutral against AI reached 9–15 at frame 2160, edge 127. Score changed from E9 to F9. Left FIRE after 2200 frames restarted at 2201. The control remained at F9.
* Two independently steered sticks caused simultaneous fatal contact with both empty at 0–0. Gopher end index 187. Stella had both fatal bits set by 192 and remained frozen through 221. Right FIRE restarted at 222 in 2P. The no-FIRE control stayed frozen. Both restarts restored 35/55 hex origins, score and clock zero, goods F0, then advanced two edges.
* Left FIRE alone after that same 2P draw selected 1P. RestartGame samples SELECT and right FIRE again. Use right FIRE for a 2P rematch. This is a mode-selection caveat for MAIN II.
* 2P neutral reached the 300-edge limit at Stella frame 5101. Flags C3 to E4, clock 2B to 2C with overflow bit already set, score 12 hex (2–1). Stella selected 2P via right FIRE at start. Gopher selected via SELECT.

## Reproduction
Use approved V1 bin and lib in PATH and LD_LIBRARY_PATH. Run bash build.sh, python verify.py, then python audit.py from this directory. Stella uses SDL dummy with actual joystick commands. State offsets are specific to this build. Saved bytes 144 through 173 represent C1 through DE, anchored by the five A5 guard bytes at offset 190 and cross-checked against initial histories, scoring and Gopher observations. data.json columns are frame, head0, head1, Joy0, Joy1, phase, flags, clock, score, goods.

Run bash gopher.sh for the recorded Gopher scripts. The debug STICK FIRE and NOFIRE commands emit unexpected event data after the end. Do not count those as restart evidence. Audit considers timing only through match end, excluding startup. Stella provides the positive and negative restart tests. Overlapping exploratory reruns are not counted. Original LAB VI full ZIP SHA256 2939ad8e023330cec9a6f469b6154bd02a125ac83939e882fba6277e3ba57ece verified 506/506. Rerunning its labvi/game_pixel.py against archived captures gave exact 24/24 across four directions. The original 13.75 s gameplay clip predates this supplement.

V1 ZIP b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b and X11 helper 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37 verified. Fresh bootstrap passed native DASM and Gopher regression 1800 frames. Local AF_UNIX socket creation denied, X11 capture unavailable. The original archive contains SMOKE_PASS. No fresh full SMOKE_PASS, new pixel captures, visual restart checks, WCET/stack proof, fairness proof, human playtest or independent qualification. Earlier limitations otherwise stand. No next lab, E10, PAL, E9 changes, merge or release.

Gopher measured 2159 solo + 187 steered dual + 5100 neutral dual = 7446 complete frames through the three endpoints. All 262 lines, guards intact at sample times. These paths share prefixes. No inference about untested paths or post-FIRE timing. See audit.log for raw endpoints. Run the scripts from the extracted ZIP with its directory structure intact.
