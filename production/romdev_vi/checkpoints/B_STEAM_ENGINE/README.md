# ROM VI Checkpoint B – locomotive and rail presentation

Base: ROM V exact commit `0504524be571d7c8be431cd99d55995f810b0e82`, ROM SHA-256 `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`. Continues from published checkpoint A `0957a2992aa886e3b6d98c0f7deba3fede6f8c3f`.

This candidate changes only presentation and test tooling. The horizontal locomotive uses an asymmetric single-colour side silhouette (cab roof, chimney, boiler, separated wheel pixels), with TIA player double-width and correct horizontal mirroring. Vertical motion retains the dedicated vertical mask. Rail-field neutral gray is raised one NTSC luminance step (`$06` to `$08`) in all six rail palettes; signal, crossing and status colors are unchanged. No map topology, switch, cargo, collision, score, movement, difficulty or sound code is changed.

The development pixel oracle models the horizontal TIA double width. The level-9 reset oracle accepts a legitimate same-bank reset when score is capped at 9,999, while retaining route, phase, cargo, bank, delivery-count and monotonic-score checks. Eight positive/negative cases cover this boundary.

Native DASM output: 16,384 bytes, 4 × 4,096-byte banks, F6, no cartridge RAM, NTSC. Candidate SHA-256: `c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004`.

This is a preserved development checkpoint pending the ROM VI GitHub Actions emulator run. It is not a product-approved release.

The oracle micro-suite additionally verifies a valid and invalid map edge and valid wrap, stalled and skipped movement phases.


Checkpoint B revision 2 corrects the Atari NUSIZ value to `$35`, which selects one double-width player. The first published B trial used `$34`, selecting two player copies; Actions caught the visual mismatch (128,060 pixel errors in 1,999 rendered frames). The superseded trial remains in the previous commit for audit.
The corrected `$35` raster measured a one-color-clock start offset relative to the old single-width assumption. The pixel oracle now expects the observed origin (`coord - 2`); its fixed-origin pixel check remains exact and does not tolerate a search offset.
