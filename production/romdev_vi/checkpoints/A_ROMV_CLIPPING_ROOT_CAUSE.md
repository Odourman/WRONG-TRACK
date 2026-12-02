# ROM VI Checkpoint A — ROM V clipping diagnosis

Base candidate: ROM V, source commit `0504524be571d7c8be431cd99d55995f810b0e82`.
ROM SHA-256: `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`.

## Observed root cause

The active map kernel renders only the first 44 vertical object rows before clearing GRP0, GRP1, ENAM0 and ENAM1 for the lower status band. The bottom-lane locomotive's origin is object row 39 and its six-row bitmap projects through rows 39–44. Its last two bitmap rows fall beyond the playable picture and are removed by the HUD-boundary clear. The matching wagon sprites share the same six-row limit.

ROM V's development pixel oracle silently skipped expected sprite pixels at internal signal row 200 and below. Those coordinates include part of the rendered map, and this exception hid the missing rows. The independent raw RGB screenshot at frame 261 shows the clipped sprite directly.

## Independent reproduction

The exact ROM V binary was rebuilt locally with the repository's native DASM binary and matched the prescribed SHA-256. A pinned Gopher2600 v0.55.0 probe then ran 12,000 active frames with raw TIA pixels enabled. The corrected oracle reads the sprite rows from the exact built ROM, asserts every lit pixel, and treats projections outside signal rows 36–207 as clipping. It now fails the known ROM V candidate as expected:

- 12,000 active frames; exact ROM V SHA above.
- 1,444,084 in-bounds sprite-pixel checks.
- 165,168 total pixel errors, including 145,824 expected sprite pixels projected out of the game band.
- 3,410 frames with clipped locomotive pixels; no wagon clipping was found in that route.
- The probe exits non-zero, so this is a successful negative control.

This checkpoint leaves ROM V's assembly and binary unchanged. It contains only the development-oracle correction and raw evidence. The following candidate change will reduce player sprites to a four-row graphic, which fits the measured bottom-lane window without changing track coordinates or kernel timing.
