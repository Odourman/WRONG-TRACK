# Resource and timing budget — final candidate

- **ROM:** four F6 banks × 4,096 bytes = 16,384 bytes, exact. The four banks have distinct contents.
- **Cartridge RAM:** 0 bytes.
- **RIOT RAM:** 128 bytes available; game state occupies this system RAM. No cartridge RAM is accessed.
- **Stack:** reset initializes SP to `$FF`. Static call-depth audit plus a Gopher2600 break at `Coord` measured SP `$FB`, meaning four stack bytes used and 124 bytes remain. The deepest observed call chains are `Frame → Render → Coord` and `Frame → Update → InitPath`.
- **Raster:** normal Gopher2600 frames report 262 total scanlines. The Stella libretro video callback exposes the cropped 160×228 display surface, not all 262 lines.
- **Timer sampling:** 120 frame breaks at `WaitOver` on the corrected ROM observed `INTIM` values 1–10. This is a conservative 64-cycle minimum at that particular Gopher2600 PC sample. Prior production probe files reported 4–5 ticks for their own input traces and sampling run; emulator/sample profiles differ. This timing reserve is narrow and remains a review item. The same 120-frame Gopher method observed 1 tick on ROM Development III and 0–1 on P5a.
- **CPU:** 6502; one NTSC frame contains 262 × 76 = 19,912 CPU color-clock cycles. Visible kernel and timer loops are unchanged; no PAL path was built. The harness did not expose a reliable whole-frame instruction-cycle total, so no unsupported average/max CPU percentage is claimed.
- **Audio:** TIA channels are active in emulator captures. The longplay MP4 contains AAC audio captured through Stella's libretro audio callback; raw stereo PCM and WAV are included with the evidence.
