# WRONG TRACK! – 30-trick research ledger
Source: historical original 01–30 Let Me Out! appendix (2026-11-16), project FR1 source registry and native reports. Frozen G SHA-256 33c01ab0a6fc1f844ce962561971336f208a05c73918308e6c2e1489a72d219d. Architecture checks are not equivalent to 30 executed ROM tests.

| # | Technique | WRONG TRACK! applicability |
|---:|---|---|
| 01 | Sprite multiplexing | Relevant only for disjoint Y or bounded allocation. Never remove either locomotive to display a pickup; ensure all free cargo retains a coarse fallback. |
| 02 | Mid-scanline GRP rewriting | Both locomotive GRPs are already written per row. Extra stores require a legal second copy start and real beam timing. |
| 03 | Venetian blinds | Existing two-line renderer separates track and wagon rows. Compare actual sequences and shape legibility, not ideal static fields. |
| 04 | Sprite flickering | New order permits bounded flicker. Keep the coarse pickup visible; rotate optional detail, measure max temporal gap and avoid bright area flashing. |
| 05 | Dynamic playfield sprites | Existing nine bodies fit sparse spans on 4-clock cells. Vary free height independently; color per object requires more than a static mask. |
| 06 | Mid-frame sprite resizing | NUSIZ may widen a marker but shares register with engine. Verify player bits and engine pixels while setting missile bits. |
| 07 | Asymmetric playfield | Existing nonlinear P/Q tables plus left/right stores are core. Additional shift may leak/wipe near midpoint; test both ends and seam. |
| 08 | Two-line kernel | Main direction: even track rows, odd cargo rows. Move row-state update out of worst odd path; instrument even timing separately. |
| 09 | VDEL / delayed graphics | Cross-player timing aid, not new capacity. Not needed for color/height; useful only with an alternative matched bitmap schedule. |
| 10 | HMOVE fine positioning | Necessary for independent missile/ball X; require visible bar and no-wrap/drift checks. |
| 11 | Late HMOVE | Work with normal HMOVE first; hardware timing and artifact risk, unnecessary for PF. |
| 12 | Raster color changes | First priority: high-contrast odd rows, established rail gold on even rows, steady at 60 Hz. Measure odd gate color bleed and protect gate readability. |
| 13 | 48-pixel / six-digit score kernel | Timed GRP example, not transferable full-board capacity. Scores and title protected. |
| 14 | Multiple display kernels | FR1 showed dedicated gate path is possible but added dispatch/memory pressure. Consider prior-line branch or specialized gate island, not identical failed dispatch. |
| 15 | NUSIZ sprite duplication | Fixed spacing can't cover three arbitrary slots; only pair matching spacing with fallback for others. |
| 16 | Sprite reflection | Existing locomotive L/R symmetry. Free container should be orientation-free; REFP does not move missiles. |
| 17 | Missile / ball reuse | M0/M1 share engine colors; BL shares PF color. Require same-row maximum and correct position, not aggregate duty alone. |
| 18 | Playfield score mode | Halves inherit engine colors, confusing neutral pickup and seam. Potentially useful only for owner accents with protected rails. |
| 19 | Playfield priority switching | Changes occlusion, not capacity; preserve locomotives at junction, gate, station and overlap. |
| 20 | Hardware collision latches | Observe drawing if useful but never replace topology-based pickup, score or movement with pixel collisions. |
| 21 | RIOT timer scheduling | Preserve #44/#37 and accepted phase windows. Inspect actual INTIM margins and 262 mature scanlines. |
| 22 | Stack / RAM sharing | Render scratch has only phase-local lifetime and is reused by HUD; never spend RAM guards or stack budget. |
| 23 | Undocumented 6502 opcodes | Not a first choice; merely theoretical byte savings don't prove compatibility. |
| 24 | Precomputed tables / cycle-exact kernels | Preserve nonlinear P/Q tables. Try compile-time sparse alternatives before speculative per-line dynamic allocation. |
| 25 | Stack-based TIA register tricks | Risk to RAM/stack overlays; don't use SP as scratch in live bank-call paths. |
| 26 | Timing-based horizontal scrolling | Fixed world/grid; fake motion obscures exact pickup positions and gives no resource gain. |
| 27 | SCABS | Excluded, requires special cartridge logic contrary to standard NTSC F6. |
| 28 | Superchip / Supercharger / extra cartridge RAM | Excluded, 128-byte RIOT-only hardware contract; does not add a TIA color channel. |
| 29 | DPC | Excluded, different hardware. Architecture ideas only, no assumed extra draw time. |
| 30 | DPC+ / CDF / ARM | Excluded, different mapper/extra computation. |

References: [Steve Wright's Stella Programmer’s Guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), [FR1 native delivery](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756025513), [Overlay negative delivery](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717583614).
