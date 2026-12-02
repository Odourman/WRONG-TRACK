# ROM VI Checkpoint B – locomotive and rail presentation

Base: ROM V exact commit `0504524be571d7c8be431cd99d55995f810b0e82`, ROM SHA-256 `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`. Continues from published checkpoint A `0957a2992aa886e3b6d98c0f7deba3fede6f8c3f`.

This candidate changes only presentation and test tooling. The horizontal locomotive uses an asymmetric single-colour side silhouette (cab roof, chimney, boiler, separated wheel pixels), with TIA player double-width and correct horizontal mirroring. Vertical motion retains the dedicated vertical mask. Rail-field neutral gray is raised one NTSC luminance step (`$06` to `$08`) in all six rail palettes; signal, crossing and status colors are unchanged. No map topology, switch, cargo, collision, score, movement, difficulty or sound code is changed.

The development pixel oracle models the horizontal TIA double width. The level-9 reset oracle accepts a legitimate same-bank reset when score is capped at 9,999, while retaining route, phase, cargo, bank, delivery-count and monotonic-score checks. Eight positive/negative cases cover this boundary.

Native DASM output: 16,384 bytes, 4 × 4,096-byte banks, F6, no cartridge RAM, NTSC. Candidate SHA-256: `047cd43da95932c80ed680242870bc382ab11f46e5a032b98fa866b33cc8c814`.

This is a preserved development checkpoint pending the ROM VI GitHub Actions emulator run. It is not a product-approved release.

The oracle micro-suite additionally verifies a valid and invalid map edge and valid wrap, stalled and skipped movement phases.
