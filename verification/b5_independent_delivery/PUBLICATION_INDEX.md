# Integrated Architecture Verification I — publication and readback
Disposition: **INTEGRATED_VERIFICATION_PASS_WITH_LIMITATIONS**. Frozen B5 commit 54ca72f71fe5cb3f62ef4d2bf2ea4e6f710e6a15, ROM 781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48 (16384 bytes NTSC F6). No product promotion.
 
## Permanent archive
- [Drive folder](https://drive.google.com/drive/folders/1uLO_7YiIqa_ev_B6z591fV7pFjh-LxuP)
- [Complete evidence ZIP](https://drive.google.com/file/d/1HFJtfdG_mAK9wp5YGa5hj98EzoaQHa-W/view), 41,221,068 bytes, SHA-256 e3a55c1a03ac4375e1fad8c6798d48ac754bf8992c7ef8c43b25f2788a761cb8. Actual downloaded readback SHA matches; 201 manifest entries passed.
- [48-row CSV](https://drive.google.com/file/d/1bEHZjZruaf1yGcQnqC6zGIDucWEyEwQ1/view), SHA-256 ed609a4c7e0b698e9613d28f9e730fda7fb2b635c64df713c60b81b4f51e1523.
- [Report](FINAL_REPORT_TO_MAIN.md), SHA-256 3d100101c7c0985cd0e96e9985a89f90fbd1b8961a0506a3288cbb751df7f9fc, Git blob 19d77d9e838017ede3bf40a03c78a7ccc40f4822.
- [Matrix](SOLUTION_MATRIX_48_B5_INDEPENDENT.md), SHA-256 debd8761aa1731448e5c5c49c1290157ce0a00388c206c9f455b5d3df612ca71, Git blob 77f83505b6627d6501e6e3d989333ee5fd8ffebd.
- Source/analysis/raw summary tree commit 3ad369c3615d51a91e766531175405e4814f03da, 60 delivered files read back; independent_model.py and timing_harness.c Git blob hashes match local.
 
## Exact CI artifacts (Drive SHA metadata read back, local ZIP/member hashes checked)
| Artifact | Drive | SHA-256 | Manifest |
|---|---|---|---:|
| B5 five-profile primary (four policies in this ZIP) | [B5](https://drive.google.com/file/d/1MyVNSyRRA1c8MIEpMCd-9osr_SXQkeMi/view) | 4d1443c2f6fb6a0db4f1745b900ca361d28c81b0c428556ad0375e994c80f40a | 57 |
| B4 negative | [B4](https://drive.google.com/file/d/1UrQzSw2v_oVzK_C6LAG3KWQag5P8dESS/view) | ef8a77e33921ff1aadb0005a78f38627590a1f128ac52f8c5acebcfe4630695e | 35 |
| B5 targeted | [Fixtures](https://drive.google.com/file/d/1XGDB1CzSO44L1mGXL-DnNNdapCubAtlj/view) | 715da5c9b3234f5d3f405c1992e67708fe1eca4e4ac6ab4ec7cc8668fc7170ab | 14 |
| B4 targeted negative | [Fixtures](https://drive.google.com/file/d/1KFAThYr2nZPqyo3lcPKAVwut2ooycwF0/view) | 0cf65c03e70405cdaaa2dff47b84ce6c43afc3f3716cfff8a6be4617df95c3a6 | 14 |
| Natural witnesses | [Natural](https://drive.google.com/file/d/19exrsmBihkmMfXUrmxmn1XBkZvQtuXaE/view) | cd6924d6e8fe5ded7dd1716128e36ce7180ca28960eb79f5418062190f0c330c | 14 |
| RESET/TIA windows & full longplay | [RESET](https://drive.google.com/file/d/1_icJ-fqVmPWaxx-W9pS5fdsC0iOFLNoF/view) | 834194dbf36c846e4d1dd9aed3863dbb752b4da56e3f80c068a6600bf013aa3e | 25 |
| Actual RIOT stress | [Stress](https://drive.google.com/file/d/1dR8MSNhA_iyBfRoPbCRRJq7jE1Y7rPP-/view) | 6e1ae9e51235ba15088700e8a64b0c0b492916c5a863324d823951d08225d628 | 14 |
 
Total 173 internal CI manifest entries. The raw film in RESET ZIP is pv-nine/longplay.mp4, SHA-256 bd2c4380eddd546ed2348c0ba470809a8d475bd751481818dd0415b7574cc0be, 15,769 frames, actual TIA audio. Large raw data and movies are stored permanently in Drive, referenced here rather than duplicated as large Git blobs.
 
Runs: [primary 47933594611](https://github.com/Odourman/WRONG-TRACK/actions/runs/47933594611), [fixtures 47934482437](https://github.com/Odourman/WRONG-TRACK/actions/runs/47934482437), [natural 47935862432](https://github.com/Odourman/WRONG-TRACK/actions/runs/47935862432), [RESET 47936358785](https://github.com/Odourman/WRONG-TRACK/actions/runs/47936358785), [stress 47936935631](https://github.com/Odourman/WRONG-TRACK/actions/runs/47936935631). Expected B4 failures are preserved as negatives. Full limitations and next steps in report.
