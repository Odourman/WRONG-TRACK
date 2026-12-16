# 06 | Source ID Registry
Version 2026-12-16 / MAIN V / AG1 JOINT REACHABILITY AUDIT I. Bindande live-order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7764420757. Föregående styrpaket c2b35ce9e5b89cf6500414c7674ac639863d649b bevaras historiskt.

## Aktuell auktoritet och stoppgrind
REPAIR_NEGATIVE_ACCEPTED / CORE_TIMING_PASS_BOUNDED / NEAR_GATE_TIMING_FAIL_CONDITIONAL / R4_INCOMPLETE / REACHABILITY_AUDIT_AUTHORIZED / NO_PROMOTION. MAIN V är samordnare. R1–R3 avslutade, R4 avbruten enligt bindande stopp; tidigare implementationsmandat STÄNGT. Enda aktiva mandat: ROM DEVELOPMENT – AG1 JOINT REACHABILITY AUDIT I, diagnostik utan produktändring, J1–J4 enligt live-order. RABC fryst negativt experiment SHA256 045d60301a8b9408c368909ff2eac15139d16db0431e699aef58e915875ffdb5, leveranscommit 181a32202323e69a7ebc9f874f91309066e573f0. M exakt kontroll; C2/W/ABS/RA/RAB och samtliga andra frysta versioner orörda. G1 FAIL, G2/G3 HOLD. Ingen optimering av ContactBank eller annan produktkod, fjärde reparationshypotes, tredje renderer, fullbredd F8, ny godsändring, HEALTH-implementation, självständig VERIFICATION, merge/release/PAL/E10/LAB IX. Ingen ny mekanik- eller grafikkompromiss. Nästa gate MAIN-intake av nåbarhets- och ljuddiagnos; separat beslut om framtida reparation/arkitektur/design. Historiska delar nedan är INTE nya mandat; vid konflikt gäller live-order.

## Nya permanenta referenser
AUTH-JOINT-REACHABILITY: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7764420757. REPAIR-HANDOFF: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7758941214. REPAIR-ZIP: https://drive.google.com/file/d/1blWDvYGVxeXd-pbhlr5WXYHKWpsviyh_/view, 36436181B SHA256 1d9f547ef2ebfdc7e29b68f62b4fd58fb8a38b9146f914fdeaf451e43cbf5419, 1220/1220 manifest, exakt payloadtäckning. REPAIR-REPORT: https://github.com/Odourman/WRONG-TRACK/blob/181a32202323e69a7ebc9f874f91309066e573f0/research/ag1-targeted-timing-repair-i-20261216/REPORT_TO_MAIN.md, Git blob 0e5344ef7440cf67a51628015a36d3ad2b8fddcc. REPAIR-BUILDER: samma commit build.py, Git blob 75360a77e4bf8121ca3b9137fad46b7d4919b8dd. REPAIR-RA SHA256 77250ff22808d879e599cec0d407d6b2b3a2ed949cdbbb6c120dfc8013a3916d bankdiff51/0/0/0. REPAIR-RAB SHA256 ba27b6d7230135ec153004f1e68a14b06f2fada672e082bbb45402ea7f8276be bankdiff203/0/0/0. REPAIR-RABC SHA256 045d60301a8b9408c368909ff2eac15139d16db0431e699aef58e915875ffdb5 bankdiff203/365/0/0, 16384B F6, negativ fryst diagnostikbas. WT-AG1-AUDIO-001 OPEN conditional discrepancy, ej bevisat hörbart produktfel.

## Historisk referens från föregående styrpaket (inte nya mandat)
## Auktoritet
| ID | Beslut/källa | Referens |
|---|---|---|
| AUTH-REPO | Historiskt fryst main, 20e431862a82857b10c23519c4190853e09e6c1a | https://github.com/Odourman/WRONG-TRACK |
| AUTH-ISSUE | Arbetsorder/handoffs | https://github.com/Odourman/WRONG-TRACK/issues/2 |
| AUTH-DRIVE | Huvudmapp | https://drive.google.com/drive/folders/1yNrAcliPWbv-T8ypi95yMi07tK8Cp-N4 |
| AUTH-IX | Användarens design IX | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7653001654 |
| AUTH-VIII | Forskningsregler LAB VIII | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7653623220 |
| AUTH-TIMING | Tidigare oberoende scoped timing-verifiering | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7673096335 |
| AUTH-RIM8 | Lokreferens/freight scope | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7676322320 |
| AUTH-H9 | H9/BALANCED art | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7704196996 |
| AUTH-EXACT-STOP | Exakt renderingslinje stängd | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7699976240 |
| AUTH-ADAPTIVE-STOP | LAB IV och adaptiv linje stängd | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7708442036 |
| AUTH-RAIL | Prioritet räls, originalpunkter | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7709511749 |
| AUTH-CORNER | Raka hörn acceptabla | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7709783604 |
| AUTH-SINGLE | SINGLE ROW val, WT-TIMING-001 | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7710821534 |
| AUTH-STATION | B1 station/perrong accepterad | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7712371459 |
| AUTH-B2-REJECT | Randig bom underkänd | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7712985547 |
| AUTH-B3C-REVIEW | B3C review, teknisk omfattning | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7714237956 |
| AUTH-B3C-ART | B3C bomform accepterad | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7715326694 |
| AUTH-B4 | B4D handoff | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7715842106 |
| AUTH-B4-REVIEW | Färgspill, 7560 checkpoints saknas | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7715949835 |
| AUTH-B5 | Historisk avslutad utvecklingsorder | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7716098263 |
| AUTH-B5-STOP | B5 stängd | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7716585264 |
| AUTH-OVERLAY | Historisk overlay-order | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7716961080 |
| AUTH-OVERLAY-HANDOFF | Slutrapport | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717435487 |
| AUTH-OVERLAY-STOP | Overlay-stopp, historisk disposition | https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717583614 |

## Frysta ROM-identiteter och evidens
Alla nedanstående ROM-kandidater är forskningsreferenser, inte nya produktgodkännanden. Exakt hash före arbete. Historiska identiteter kommer från tidigare MAIN-beslut.

| ID | SHA-256 | Exakt källa/artefakt |
|---|---|---|
| TIMING-CLOSURE | 8b1a3211a8942be5136190fa13d2eae4c2c16189433114ab81c4f83237aeabcb | commit 22959e951916ddb3125d7adf2d702229922a62b0; https://drive.google.com/file/d/15opz4HCGbd1UyaPruwnaIeXzuesHbUGT/view |
| RIM8 | 8f5c572dfa4f7276d9591566adea69d213b0dcaa6e9e80dd8af7c2dca24828ee | AUTH-RIM8; bevarad forskningsreferens |
| DOTTED-COMBINED | 4490c9cad98caa62bee56c9f355e537dc5bbf184e9b7e5580b04ed33a27cb636 | https://drive.google.com/file/d/1Laf8JDAK7c1ZDw0uMAf4o6XqiwS_ZVvJ/view |
| SINGLE-ROW | fd43767b58054356a18b9c770f413d2ad54d516ecda52c0a9295b4944db3809c | commit fd707d703d37256c2c474b5b59238fe899a3fbb1; https://drive.google.com/file/d/1jp-Sq8aIE3p6SqMj1PlZcyhfj-acnnap/view |
| PHASE | a6b147315c96d2dc05a484f181d8f413fb2f0bbe95ac05f72628056422317f3f | AUTH-SINGLE, rail archive |
| STATION-A | d0b446bac539e7fe9cbfe037051a36b1d081978912b95f4156aea9dac8382d18 | https://drive.google.com/file/d/1Tb2meuiL9Yc5kmaGvUo0Rrsl4BvMBCzG/view |
| STATION-B | 8e7f3065c7b945713560260298641046dd4c01e97e9b91dfd58f6227d5578b12 | commit ce05d1343ae7ea4e4fe119a5e11fffea0b86abba; https://drive.google.com/file/d/14ai7AL9QRqLv2YQ4lkSkb4xxmKGJxvgG/view |
| B1 | 9514010a28cc61c08fa62c14da1240e8aa8b86fbfaef1fd41cac7a573842baa8 | commit 7e3533db82c80d332d86bd3a2a1f79e3250ca74d; https://drive.google.com/file/d/135Ye1NFyq0us5ddoPGSItj1ONeptqmXh/view |
| B2 | f72254ec7cbb5555a77ecbc4ea644b45ee432569c777362304b25af1102afb70 | commit c54c251a62c32f7b35f1baad2abaee51fa1c30b4; https://drive.google.com/file/d/1MDn-6t_v7zET8mmUVJvaSkLrUlxXuxuH/view |
| B3C | 280327cc79705c320cfc98e474462084548fcb1f9a0a21571d7889bf321a8aab | commit fdddc38bc0d68931c385b37cdf1a5b249919e096; https://drive.google.com/file/d/18lGy0tP7fMjwjM_jr1KeRh-IThNMjDgs/view |
| B4D | 1d09a51cb9dc8e08b20118e799f10a7b3cb24aa0c59ba6cda04f21ac3c219c18 | commit 2d02387211ea6bcde4fab2e57bd61ac6afaaf1f9; https://drive.google.com/file/d/186PfYDQn2nP9naOgnX1kFDQ61NeojbLw/view |
| B5-GRAY | 7fefb324121ce6d8fe03a12a538aaf57f3a9a04ab3a6a1ece853cb447ecfd6fa | commit 43c86e7208ecfc0c596c5eb037a2dddef5f4641f; https://drive.google.com/file/d/1MYbUWayXOtcozXJmAQFaCfyi8CwRnBrw/view |
| OVERLAY-TRY | 80e6d93b75403ef152a29aa006614732a1868f79a5cbae98e7fed7009b950b35 | Underkänd, results/A3_game_try/game.bin i OVERLAY-FULL |
| OVERLAY-HUD | d72005e4dea2939a805e33e98e7275836baa309358a109322aed60cbc290bcd3 | Underkänd, results/A3_game_HUD/game.bin i OVERLAY-FULL |
| OVERLAY-DISPATCH | ad4de2b2e51235ce10f6ddea694272d2a2ba098bf35cbec231b8ccdeac613bae | Diagnostisk kontroll, results/A3_game_dispatch/game.bin i OVERLAY-FULL |

## Kompletta arkiv och råmaterial
| ID | Drive | SHA-256 (arkiv, tidigare registrerad) |
|---|---|---|
| TIMING-CORE | https://drive.google.com/file/d/15opz4HCGbd1UyaPruwnaIeXzuesHbUGT/view | se exakt handoff 7672025866 |
| TIMING-RAW | https://drive.google.com/file/d/1IwzWWGt6K6jqZCJlo90jjTkCJg8dH6Pm/view | se exakt handoff |
| TIMING-VERIFY-CORE | https://drive.google.com/file/d/10GV1uQSlahn-RTRwChvnw4XZ1Qn-jpGI/view | a6948dbda15f085761e379dea30ec2ccb4ba19efa484c51de13386f09805ebc7 |
| UNIFIED | https://drive.google.com/file/d/1Gv-32j_5DAMmand2e_85hMPYtJRYjsKS/view | 7fb323c24b2ab7fa292f094a957bf1d4df7c57e7be1ce2180e6d72aaef3c64da |
| DIRECT-BOUNDARY | https://drive.google.com/file/d/1QtLpiIZdDf93OzNKncfzKkOOSdZwsiJ0/view | 07b52d510640130f0937c5b6a0f5cc79ea5b648ec628b697f6c38d341fdae987 |
| TRAIN-CENTRIC | https://drive.google.com/file/d/1XH1jFEL5hYNiseNxhnaMWVKXVqe_jvix/view | 34f4767cec7f9474b68422ed424c9563aadf7a9c71212f90c7553141ac55b0b5 |
| EXACT-DENSE | https://drive.google.com/file/d/1d28oQ7Tn-ziXIb22tghpg6Glc0yj-IzY/view | 2d21c07be18594d0c6ad37676e662b0ea85180930dbb64a76ad1d6cdcfa2b0ee |
| MULTI-LINE | https://drive.google.com/file/d/1Ty28L3UNc4Iby95zCLg5BT0H0DqL8Kpd/view | 3ca715f5afb3186dc3210e4bf032bbd4debaf0e8d2f1cd9c804e5dac97a3adc3 |
| ADAPTIVE-I | https://drive.google.com/file/d/1PYdUlpowvUmgfYCKCjwVUIetYGnS9-W4/view | ad7f92306d53ad230fc3893bbd4f797f0deee0b52959142d3d182d6d73e60fb0 |
| ADAPTIVE-II | https://drive.google.com/file/d/1aDZIGtJCJOULBY2t32BZaSVxbQZWtx_j/view | 15d989859f9220f87bcac53cc01c453ca5ea0a3c36308b268ed0f87b3e5c5abe |
| ADAPTIVE-III | https://drive.google.com/file/d/1rD2G96zR2PZf6oLfY5AdXIm2eWQ4RYDH/view | 8991544606e3dfd406bf4b24ba1375a7e8a7b0f82acd7e22cf8ea94f431213d2 |
| ADAPTIVE-IV | https://drive.google.com/file/d/1ORy2iNn3bRDmIbjD59u4qIj0wGhFHw0U/view | 68b0b56aeab877d1c2be06d49d98dfc71719d5290735485bc2c860dcca2f47bc |
| RAIL-I | https://drive.google.com/file/d/1zESLyw3QFl7Hg2dAkVQHLr_QRseDkkH-/view | 6b28c88aa1da10f9f7468dab60cdf189f4d3da122e24ae80213672163412cbb6 |
| STATION-GATE | https://drive.google.com/file/d/12Mi_IUWjJDbiVVDo404BzatCMaB9aWwm/view | 0e3e551b6eacd945a18658d37968a1207677b59127f923ea49856af50ba7280c |
| B1 | https://drive.google.com/file/d/1d6wO6UfXR4tyS39xx8KZLpkKJyTWhPer/view | dc73d36541f7241f2093be6840ff8bf0302a67ba2cd40f1b76900744850dcff6 |
| B2 | https://drive.google.com/file/d/1jdCoL56t5Rizw0DtYO2qJcSgWqZChWH5/view | 84dde886b6dbea124b538481b553f0684653cbb7ebd22067a6185ec31d863c3a |
| B3 | https://drive.google.com/file/d/1M2TFiHcdSPnMzOROt8hBuJy9hacYst6o/view | 651740755778ad7cf2f590f6960048f2dc755b7310a260067d7ce6975c92ce6b |
| B4 | https://drive.google.com/file/d/187wT0TShaDMLhreQ620xt2ZUi-e2Fg9x/view | fd14725f931073a5330d42b85f69844d62875029996512b08fc7b250fd19da53 |
| B5-ARCHIVE | https://drive.google.com/file/d/1VeWSXLJnjtmLwCYSa1fB40BG9027umCd/view | 621acb4a231ee68db7fb4cea2027cad1080c2c913e7256e75a3d6bcbe6bf8212 |
| OVERLAY-FULL | https://drive.google.com/file/d/1EJ5TnHndxDt6lGF-DwIljjJlAJo4YYJP/view | 4edcd79c53f20f1a033498d247e67f406843cbbdd291e6bd258d1f1867c6dbf0 |
| OVERLAY-CORE | https://drive.google.com/file/d/1Zae8niE0IO_ktL32YhGLUiaE3kObQMIo/view | 0ca1c956b6545aced79ae8489c116c8e3c7a62198570dc7727e152511b0c605d |

Overlay fryst commit 9374e0deb53126c9e0dcf62114aacb5bc6586f01; https://github.com/Odourman/WRONG-TRACK/tree/9374e0deb53126c9e0dcf62114aacb5bc6586f01/research/adaptive-sprite-overlay-lab-i .

## Visuella referenser
B3C gameplay 180s: https://drive.google.com/file/d/1HdB8Y1Mh1IOVKohmmk0ArY4RqqUR4cow/view . Öppen: https://drive.google.com/file/d/1cBNNglP53e4D-WMr4Xl5B-fI_-bVdQld/view . Stängd: https://drive.google.com/file/d/1zIMQuyYjdO7wk6q4EjaaFHNr_5ySvuxS/view . B4D gameplay 30s: https://drive.google.com/file/d/1_B3SGyn30HfIW6cdrNoEnMnOKkxBkAy6/view . B4D öppet https://drive.google.com/file/d/1RLNrc2fz1aoyZx7hfb3NWvqpjIZ1ngt8/view och stängt https://drive.google.com/file/d/1ITguwhMAGeeqBXBL0qTzkohfwWYNVaDL/view .

## Verktyg och rådgivande research
TOOLCHAIN: https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F . X11: https://drive.google.com/file/d/1gRmPef2MdPmMY-9YrJYJRSOFPG-vaeNC/view . Exakta 30-trick och externa länkar i 04. Använd inte övriga projekt som WRONG TRACK!-canon.

## Nya styrreferenser
- AUTH-CROSS-RESEARCH: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717820607 (rådgivande, alla 30 trick och projektrapporter).
- AUTH-HEALTH: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717932546 (historiskt HEALTH-mandat, avslutat). Se aktuellt mandat nedan.

## Aktuella HEALTH- och VERIFICATION-källor
- AUTH-HEALTH-CONT: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7720135385 ; https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7723157775 ; https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7751211086 (historiska, avslutade).
- HEALTH-C2-HANDOFF: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7751884739.
- AUTH-C2-VERIFICATION: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752039259 (historisk separat verifieringsorder, avslutad).
- O3 ROM: https://drive.google.com/file/d/1AePWnVuY1NAIKn6KxXwR1gnoPYT_tnCg/view SHA256 d7e923aa220c322896eec6fccbea4fa981c9125ca194a593aaba428ff88c1735.
- C2 ROM: https://drive.google.com/file/d/1vHbYK5xK9NnZ__9H2l_jLmcTQ3p3PsMb/view SHA256 44d80f0a5d39190f93290af74d8d9e03e80001627eb6f9006f899efa26c0125b (16384 B).
- C2 SOURCE: https://github.com/Odourman/WRONG-TRACK/tree/7f767b821610c1a2410c724f307ac523c57a3e2f/research/health-c2-final-20261215; patch SHA256 9101f5dd4ffd6a3f8ee49a2038dfce6592fe93d99af06cdbd21e6c9447253e7b, blob c56c3eb0be5e98fa14ccb3a0b96ada33243faa1d; rapport blob ee063ccab6fc3efc4c1e8d67c93b5b576cf518ca. Full rapport https://drive.google.com/file/d/1zSDihHLZNwnZVQBd89C0bfaSFMKrYvmc/view SHA256 0de9359bc2339e4b322e2e1eeb9bb21259fd2ae579f162a863877676520e7530.
- C2 ARCHIVE: https://drive.google.com/drive/folders/1VG7vb4XqisJHgxm01yWqlQ9V1Y3mIm5B . Full ZIP 124503460 B, SHA256 ac65072cd42c1ed6550a80eff18966862f135ed41ace906df3e6fb266ae65942. Part00 https://drive.google.com/file/d/18vdDB1mNb1h86JgA9_zVDz7hPh2ojJab/view 74d60c861547d14865f76cf7a0d68955a0ad31c1304d314cd2d4bc34abbf1f72; part01 https://drive.google.com/file/d/19qRY5cg36bBx214dip0U6qSkUPyZ9rzs/view 773cb98dde6e631fa7624bea3c829cde5a62f4857f961a907daf260f6c57372f; part02 https://drive.google.com/file/d/1-Fwlu3c9snN0HP7CA67Kh_wKFjZ53UMR/view cbdb679c0c934ba1985b970d259deb852a51b041ee5d06e97a8a474837c2f7f6; checksum https://drive.google.com/file/d/1Qq4Di1yxf2_f2T-WyUvzPOwC0-CDugRw/view; reassemble https://drive.google.com/file/d/1KDqwZ8VRz0-B7MKDEOHozfJ7d29lmZha/view; reproduce https://drive.google.com/file/d/1KICTZaEBJEdsdrSj44xgA3zYhwuR1NUb/view.
- C2 VIDEO https://drive.google.com/file/d/1qOPqEBeChoZUZ8b7Vx3noXiXzD56N0Nv/view SHA256 da1cf71cb9fe19a360bb9b1508295ced3cd51000c3675cdc297511e6f6e61c9c 184s, exakt A/V-sync ej kvalificerad.
- HEALTH CHECKPOINT https://drive.google.com/file/d/1tq0v7Dcyda3dAyxbcvcRvbgc3G6Uu9QJ/view SHA256 dcc51aac5b32ffa6466fa2c645196053ace6c83e3e3b0b3d6b24e86ea7730c1b.
- O3 CONTINUATION https://drive.google.com/file/d/1IKIB9L4url8H36j0TajpI4za7T8IxViI/view SHA256 6f364c00db7342c61e3764034a32f04a7f56782a69a4cf30e7976957c6f1a4ae.
- O3 QUALIFICATION https://drive.google.com/file/d/1Iu5gH87axIfnQ5Y-5Ji83U-iYGdx1gvj/view SHA256 67eb38147a89b463bbe822b56c9abc97728418a9b48b415a11a0c675df4a116e.
- O3 OBSERVER https://drive.google.com/file/d/1DaNxYp-rBj7CebkP-K_CH9A6wPgft8d5/view SHA256 6d2aa15b1484b53438e1d09837b2701a160b063b54c14f54396ab2724c9c6c46.
- Approved kit archive https://drive.google.com/file/d/1ynafxW-TcJlP6iwzGXKZRqyXzIQ43mb7/view SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b; actual Gopher binary 9ed97d256504cf0c0052444f8f37e49ffd357ff90532b03d90d98c56a4547da5. Verify current approved identity live.

## Aktuell auktoritet och godsvagnsintegration
- AUTH-FREIGHT-ORIGINAL https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752504231; AUTH-FREIGHT-R2 https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752758280; R2-HANDOFF https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7753243591; R2-INTAKE https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7753627057; FREE-COUPLED-CRITERIA https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7753857399. R2 fristående avslutad.
- C2-VERIFY-HANDOFF https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754654475; C2-VERIFY-REPORT https://github.com/Odourman/WRONG-TRACK/blob/c31fdf240547298ccb66fe07536b9598a690005a/research/verification-c2-20261216/REPORT.md blob d3ca7a9d1f395a615bddb9a15034498155f2f3c8; C2-VERIFY-ZIP https://drive.google.com/file/d/1eDa-gPgOAV8DdOikBrmO1zMcdVetXdDw/view 34519209B SHA256 bb0bae2ad959916e8cf2368754cc6c75643f258db0655b35ac7123489da2e49e,715 manifest; folder https://drive.google.com/drive/folders/1HLVC881gNSsVVgXlN7kBCu84s2oPHktG; commit c31fdf240547298ccb66fe07536b9598a690005a. Accepted PASS WITH LIMITATIONS.
- R2-EVIDENCE https://drive.google.com/file/d/1v30r_1BPQ-7v77gfg2yexjxupwLPvS7f/view 6447441B SHA256 70e98c0b9d062d81263e89704058e053fa2f552fdb74af3a9962dba7bf6d9f12; folder https://drive.google.com/drive/folders/1BeiSrvZNEmlB63IIsbh-5niFKK2rGWSj; commit b3d830ae8914689e5d1136cfa6d808187ec711b3, https://github.com/Odourman/WRONG-TRACK/tree/b3d830ae8914689e5d1136cfa6d808187ec711b3/research/freight-readability-r2-20261216. Video https://drive.google.com/file/d/18dJT9vdbCcaWzHG8rfImwvylLmc8rwfn/view, PNG https://drive.google.com/file/d/1-K1RI2Vq1GB_2dXYqgS4aiFXW_Bdd-zB/view. T1_white SHA256 fda9c38cb775eea02bf65be10936f8aac28b82e685ff9a12332de0d05a5180a8; T2_replace_hybrid SHA256 0d41947adde5e896448a1ef8764d3dc09c213e83d06afcd2d4b235d1b486fde0; T2_replace_gate72_fixed SHA256 e37dbefbc038b7d066c681d78e5f139e3b5c369f70fe9e02d771a4a1daf8441d. Standalone only.
- AUTH-FR1 och MAIN-IV-C2-INTAKE: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754977062. Historisk FR1-order, avslutad som delleverans; C2 godkänd avgränsad bas. Se FR1-intake nedan. Ingen produktpromotion eller senare fas.
- HIST-C2-GOVERNANCE: https://github.com/Odourman/WRONG-TRACK/tree/b3e1ea473d39ba99d957f8c22c81dc0be98f0e38/docs/project-governance/2026-12-15-C2-VERIFICATION.

## FR1 permanent slutleverans och aktuell auktoritet
- FR1-HANDOFF https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756025513; FR1-INTAKE https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756128606. Kampanj avslutad, FR1-W fryst spelbar komparator ej artgodkänd, H blockerad, R ej byggd, WT-FREIGHT-001 öppet forskningshinder. Vid FR1-intake inget aktivt utvecklings-/verifieringsmandat; ersatt enbart av AG1 bommandat.
- FR1-COMMIT 8ce62f90afff2260c66d3b97850cdcb80c099a96 https://github.com/Odourman/WRONG-TRACK/tree/8ce62f90afff2260c66d3b97850cdcb80c099a96/research/freight-game-integration-i-20261216; report blob bf0ef6229a2a25a6028fd59dfcb114435064d404; ROM Git blob eb0e00bc8190236767f69d8fed509778cfea2102.
- FR1-W ROM https://drive.google.com/file/d/1751jaBJJO3X0dQRaXG52WEDv7ngB3nIY/view 16384B SHA256 78d12f431f79be9e49530bbd570e293b73acc8e8a1c5b530a31fcf7b34739b2e.
- FR1 folder https://drive.google.com/drive/folders/1MtpA37IaIsYguy-NuYhC8-vfosQ-3AwE; core https://drive.google.com/file/d/1-7uOsx0OA6ZEioPYdCqCSju3Rjxtqizv/view 31420406B SHA256 f7a74e367e3f8045e78e7be7169db2ae65913d298b29127a8b7b9384099dec9d; raw media https://drive.google.com/file/d/1iGHDiGaraDYS0gWXGr_P_RSo9GrQXxUB/view 41448442B SHA256 8021e06ff2ed5f92372d8cc1995272171bd7307696a16153a5d5c9df10c8e29c;769 manifestposter verifierade av MAIN.
- Video https://drive.google.com/file/d/1qsx6XOQdO7vTO6RqrZ83wM8b3XSuqyip/view; matchad board https://drive.google.com/file/d/1r2LU4Vr3eZW3QbSC4rBw6JHbUIln5F1R/view; oparad Stella https://drive.google.com/file/d/1mCUuBuxkMMQ5iNyv1WV93Bqs702SyHAx/view. Exakt A/V-sync ej bevisad.
- HIST-FR1-GOVERNANCE https://github.com/Odourman/WRONG-TRACK/tree/27c0a2dba78b49e3d955b0456408a558b96e8608/docs/project-governance/2026-12-16-FREIGHT-GAME-INTEGRATION-I.

## AGD I och AG1 auktoritet
- AUTH-AGD-I https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756360761, exakt OPEN-paritet https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756450618. Avslutad statisk förstudie.
- AGD-HANDOFF https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756697823; supplement https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756763252.
- AGD-REPORT https://github.com/Odourman/WRONG-TRACK/blob/bcb927e891dc20a9d318d96c27745d5ac0180df0/research/alternating-gate-design-i-20261216/REPORT.md, blob 2d670d56f78fa66785b417c077c720b3de078015; AGD-ZIP https://drive.google.com/file/d/1N_LiHDSKADG9FqHWc834Xl_1rEBEWjbh/view 77771B SHA256 ea10f66114b99223b1227f251c22d790a2608d884301ece465c47e163294f0a2. MAIN actual CRC6/6 manifest och hostresultat/PNG byteidentiska. Drive root pga 404 projektmapp.
- AGD-SUPPLEMENT https://github.com/Odourman/WRONG-TRACK/blob/a480f8cb77c3a2df34caa900de0db0510531635d/research/alternating-gate-design-i-20261216/SUPPLEMENT_POINTER_SCHEDULE.md; Drive https://docs.google.com/document/d/18c0q6WxPQZiJcCHw_P8UfDhSRyhgIqoBZG4FUMYf-NA/edit.
- AUTH-AG1 https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756917482. Historisk stoppad implementation; två AG1-negativer byggda och underkända. W/C2 frysta; ingen generell promotion. Tidigare FR1-intake historiskt https://github.com/Odourman/WRONG-TRACK/tree/fbe70127ec52a835b021c99f9e2e93c42c87beed/docs/project-governance/2026-12-16-FR1-INTAKE.

## AG1 negativ checkpoint och aktuell diagnosorder
- AG1-HANDOFF https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7757490419; AG1-INTAKE/AUTH-DIAG https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7757762810.
- AG1 commit 4e67dc5b3a0d31769312644b95ecb54f12a9ae69, branch rom-development/alternating-gate-implementation-i, tree https://github.com/Odourman/WRONG-TRACK/tree/4e67dc5b3a0d31769312644b95ecb54f12a9ae69/research/alternating-gate-implementation-i-20261216; report REPORT_TO_MAIN.md, Git blob f84a14c716a544371f101009b183fbf8f8a27305.
- AG1-ZIP https://drive.google.com/file/d/1kTXfmdcrs53qAVU_ecox6GwyHff-3drj/view,41666996B SHA256 f57e9c5ba589bfaa5e9472fedf163b0101a06c96eddbebf5000c0d967f9c4cca;1047 manifest verifierade av MAIN.
- AG1-M SHA256 9e888b49f6f6255c19752b7b9c0929a0837bae6a6e13830603a8cb0acc00b00e; AG1-M-ABS d09e654a1935cdadeb749de9bf85b85322a19575a58c22667e36ce4144d2672e, båda16384B negativa timingkontroller. W oförändrad SHA256 78d12f431f79be9e49530bbd570e293b73acc8e8a1c5b530a31fcf7b34739b2e, C2 oförändrad. WT-AG1-TIMING-001, WT-W-TIMING-CONTROL-001 öppna. Inga nya produktkandidater.
