# WRONG TRACK! – CP7 full-game freeze candidate
In working project tree, build with the approved DASM (or expose it as `DASM`). Two independent build outputs must match:
```sh
bash candidate/build.sh /tmp/wt-freeze-build-a
bash candidate/build.sh /tmp/wt-freeze-build-b
cmp /tmp/wt-freeze-build-a/WRONG_TRACK_NTSC_F6.bin /tmp/wt-freeze-build-b/WRONG_TRACK_NTSC_F6.bin
sha256sum /tmp/wt-freeze-build-a/WRONG_TRACK_NTSC_F6.bin
```
For native replay the files in native/ are real controller-input tapes (two bytes per frame), not patched game states. The named tools in tools/ use the common qualified Atari environment and the same Stella callback observer and Gopher observer as CP7. Script `stella-window.py` accepts CORE BIN TAPE FRAMES OUT, and `WT_WINDOWS=from:to[,from:to]` saves exact 160x228 BGRA frames and stereo PCM. Compare with the exact source/ROM identity of renderer CP7 (`62051567d14ad95844255be5be4c374779473744`, ROM `bfb2e6b8d98dad902f55a5d6436ca38b0e6eccf915591c0f8a09ec8fc8dff5d0`). The pixel oracle replays actual ordinary palette frames; its expected win spans are rows 72–96. Ghost focus frame: route `2-641-2-3) at 10773, actual wagon x116, gate masquerade x124, and real free wagon x124 at y125. Core instrumentation capability and provenance are recorded in prior CP7.
