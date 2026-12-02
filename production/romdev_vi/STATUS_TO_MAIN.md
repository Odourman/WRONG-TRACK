# ROM DEVELOPMENT VI – status to MAIN

Status at checkpoint B (candidate SHA-256 `047cd43da95932c80ed680242870bc382ab11f46e5a032b98fa866b33cc8c814`):

| Requirement | Status |
|---|---|
| ROM V source and binary preserved | Yes; exact V binary stored under `reference/` for same-input tests |
| Checkpoint A clipping fix | Published at commit `0957a2992aa886e3b6d98c0f7deba3fede6f8c3f` |
| Steam locomotive silhouette and mirrored direction | Implemented in checkpoint B; actual emulator review is pending GitHub Actions |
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
