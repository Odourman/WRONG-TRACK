# ROM VI Checkpoint A – clipping corrected

Base: ROM V, source commit `0504524be571d7c8be431cd99d55995f810b0e82`, exact ROM SHA-256 `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`.

This checkpoint replaces the horizontal/vertical locomotive masks and wagon mask while retaining their fixed 102-byte table slots and page-aligned Shape1. It corrects the clipped bottom-lane locomotive in the current visible-signal oracle and fixes the oracle's mirror test to reverse a copy of the mask rather than mutating its shared table. No gameplay code, graph, bank selection, movement, collision, score or sound code changed at this checkpoint.

Native DASM output: 16,384 bytes, 4 × 4,096-byte banks, F6, no cartridge RAM. ROM SHA-256: `cc0327010fca3ecac08b042281a6903db8193bbde7de1c6e6336412453a944c1`.

Gopher2600 v0.55.0 probe, identical directed input trace (`255e3be3e8049505dc64f16b44e141dcaa51661700c6a306e25661234555f445`), 2,000 active frames: 2,000 active frames, all 2,000 raster frames at 262 scanlines; 0 clipped sprite pixels/frames; 0 pixel errors; 0 ghost pixels/errors; 0 position, collision, delivery, HUD, history, phase, edge, score or bank errors. Three deliveries and two three-wagon deliveries were exercised. Overscan timer minimum remained 5; minimum stack pointer 251; audio had 571,224 nonzero samples of 1,152,844.

Image: actual Gopher2600 RGB output, frame 105 from this exact ROM and input trace. This checkpoint is a functional clipping correction, not the finished locomotive-art checkpoint.
