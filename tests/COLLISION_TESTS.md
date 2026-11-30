# Collision regression evidence

The captured natural game-agent profiles observed locomotive collision kind 1 and first-wagon collision kind 2 in frame-latched play. A broader matched-seed search (18,000 frames per seed) and eight high-level gate/timing profiles also produced natural collision logs; those runs did not naturally produce kinds 3 or 4.

To verify every collision-loop object on the exact final ROM, `collision_injection.py` loads the 16 KiB candidate in Stella 8 libretro and sets a controlled RIOT state with the crossing closed. It places the crossing node in turn at Hist[0], Hist[2], Hist[4] and Hist[6], corresponding to the locomotive and three wagon positions. Each one-frame emulator execution returned the expected crash kind 1, 2, 3 or 4, decremented lives from 3 to 2, dropped cargo to 0 and set the 24-frame crash flash. `collision_injection_results.json` records all four checks and the exact ROM SHA-256.

The injected tests exercise the final ROM's actual collision code in the emulator but do not claim that a normally steered joystick run naturally caused rear-wagon kinds 3 and 4.
