# Research closure and permanent evidence — 2026-12-07

**RESEARCH_PARTIAL_SOLUTION_IDENTIFIED / DIAGNOSTIC_PASS_BOUNDED / NO_PRODUCT_PROMOTION**

This addendum supersedes the earlier report's pending CI status. [Run 47904829235](https://github.com/Odourman/WRONG-TRACK/actions/runs/47904829235): 3/3 success. G1T/G2/G2H each 23,000 active frames, 24,132 complete raster frames, levels 1–9, all 262 lines, min SP F9, zero reported oracle errors. Per ROM: 3,241,016 gameplay pixel checks, 826,875 HUD, 15,513,600 result-screen pixel checks. Min overscan timer 4/4/3 respectively. All 105 internal manifest entries verified; exact native ROM hashes match local binaries. Full state CSV and input streams equal for each policy, pv-nine raw frame MD5 list equal. Actual audio register (frame,addr,value) sequence equal (64,226 + 36,410 writes); timestamps differ (G2 7,834+4,604 and G2H 62,998+36,232 positions); raw PCM not byte-identical. No subjective audio equivalence claim. G2 first, G2H separately. Q3 helper-only 258 actual cases, no integrated full campaign. New campaign includes controller-driven starts and restart after GO; RESET not independently qualified. No independent release approval.

## Permanent Drive
[Research folder](https://drive.google.com/drive/folders/1N3zHzTkTE4ShKhcwCjLrqMTqYNIjATs5)
- [Primary archive](https://drive.google.com/file/d/1vzwS8Zu3C9EzRkBuCDZ3r7ThzsLra85g/view), 15,690,494 bytes, SHA-256 e3312f499f4b45293a661510b02ea62dbc67e2f79921de29b47be6e5e37b113b; 193 inner manifest entries verified; Drive metadata and downloaded bytes match.
- [48-item CSV](https://drive.google.com/file/d/1SyYdpncCt4ffVjILxWGD3LZQd4F9BGek/view)
- [Research report](https://drive.google.com/open?id=1KzAPgo_mnrOSgxSawxn4JG6h74MS7MzH)
- [Exact G1T CI archive](https://drive.google.com/file/d/1UtEV8DSW-XtEz_T2Mg5ToxpBxfQxCK2I/view), SHA-256 338da0287d7681618930893ca081915a9e1eefd4ff761a576ae9c3431b452be3
- [Exact G2 CI archive](https://drive.google.com/file/d/1F9rLcScNMlzTkcV5VE6uAdjwt32jFdCd/view), SHA-256 31e3efea2b06c25834efdea4f3bf3b556f81738c00f8eced3456a47ee915ce26
- [Exact G2H CI archive](https://drive.google.com/file/d/1JGke_qJaP92a_dZiNqWGO7kFqhzsFaPs/view), SHA-256 2eae498800e5c94fd7239039ca5e974b20bc753ee062e414a47fc632332fdf8b

All three CI ZIP digests verified locally from GitHub and after Drive upload via checksum metadata. Each contains actual TIA longplay, traces, input, source and manifest. Initial archive includes all diagnostic ROMs, scripts, raw local data, report and 48 issue matrix. Frozen G1T/AP3 unchanged. No main merge, no PAL. Remaining: full WCET, independent verification, new UI/kernel design, Q3 integrated tests, human and physical console tests, full external corpus.