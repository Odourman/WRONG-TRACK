# ROM DEVELOPMENT VI – status to MAIN

Status at checkpoint B (candidate SHA-256 `c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004`):

| Requirement | Status |
|---|---|
| ROM V source and binary preserved | Yes; exact V binary stored under `reference/` for same-input tests |
| Checkpoint A clipping fix | Published at commit `0957a2992aa886e3b6d98c0f7deba3fede6f8c3f` |
| Steam locomotive silhouette and mirrored direction | Implemented in checkpoint B2; first Actions run found and documented the `$34` two-copy error; B2 uses `$35`; second Actions run measured the sprite origin at `coord - 2`, so the independent exact-pixel oracle is being corrected before rerun |
| Rail contrast | Restrained palette experiment implemented; actual emulator review is pending |
| Gameplay mechanics/topology | No intended changes; needs same-input emulator parity result |
| Level-9 capped-score oracle | Predicate corrected; positive plus 8 negative input cases pass locally |
| F6 / NTSC / no cart RAM / 16 KiB | Native DASM build passes locally |
| 100,000 active emulator frames | Pending CI run |
| Five-minute longplay and media | Pending CI run |
| ROM III / IV / V negative controls | Pending CI run |
| Audio changes | None; ROM V TIA audio retained pending objective comparison |
| Product approval | Not issued; belongs to MAIN and independent VERIFICATION |

Do not treat this checkpoint as release-approved until its workflow finishes and its actual raw emulator frames/video have been visually reviewed.

The third Actions run passed parity and map verification but stopped in the short agent matrix because the probe applied the longplay-only level-9 requirement to a 1,200-frame expert profile. The guard now applies only to the 20,000-frame longplay.
The first agent metrics exposed that strategic and cautious had identical traces: the strategic gamble threshold (two cargo) was unreachable in its short comparison window. Strategic now takes the high-risk branch with one cargo or on odd-numbered branch laps while at least two lives remain. This changes only the test agent, not the ROM.
