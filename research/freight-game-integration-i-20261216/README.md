# WRONG TRACK! – FREIGHT GAME INTEGRATION I

Developer handoff under MAIN IV order [7754977062](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754977062).

FR1-W DEVELOPER_BOUNDED_PASS / FR1-H INTEGRATION_BLOCKED_IN_TESTED_SCHEDULES / FR1-R NOT BUILT / PARTIAL_SCOPE / NO_PROMOTION. Read REPORT.md. FR1-W is a playable white PF fallback, not the requested full high-res hybrid and not independent verification. C2 immutable.

Reassemble exact binary archives and gameplay video from this directory:

```sh
cat archive/part-* > WRONG_TRACK_FR1_EVIDENCE.zip
cat raw-media/part-* > WRONG_TRACK_FR1_RAW_MEDIA.zip
cat video/part-* > WRONG_TRACK_FR1-W_gameplay_60fps.mp4
sha256sum FR1-W.bin WRONG_TRACK_FR1_EVIDENCE.zip WRONG_TRACK_FR1_RAW_MEDIA.zip WRONG_TRACK_FR1-W_gameplay_60fps.mp4
```

Expected hashes and sizes:
- FR1-W.bin: 16384 B, 78d12f431f79be9e49530bbd570e293b73acc8e8a1c5b530a31fcf7b34739b2e
- Core ZIP: 31420406 B, f7a74e367e3f8045e78e7be7169db2ae65913d298b29127a8b7b9384099dec9d; 763 manifest entries verified.
- Raw media ZIP: 41448442 B, 8021e06ff2ed5f92372d8cc1995272171bd7307696a16153a5d5c9df10c8e29c; 6 manifest entries verified.
- MP4: 7867520 B, bff991a718f82657344f9464fdcb5626f5ff3711cb1d9d937bee1ecf53ab448a; native gameplay with TIA audio, 11040 frames at 60 fps, 184 s; exact A/V synchronization not verified.

Extract each archive separately and verify its root SHA256SUMS.txt. Core REPRODUCE.md has full commands. Raw-media/compressed_SHA256SUMS.txt and uncompressed_SHA256SUMS.txt are root-relative, see reproduction instructions; the core does not duplicate large raw captures.

Permanent Drive mirror: https://drive.google.com/drive/folders/1MtpA37IaIsYguy-NuYhC8-vfosQ-3AwE .
