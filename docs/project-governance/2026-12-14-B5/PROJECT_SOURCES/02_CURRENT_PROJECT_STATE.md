# 02 | Current Project State
Version 2026-12-14 / B5. Kontrollerad mot live issue #2, main och B4-gren. Snapshot ej ny fasorder.

## Aktiv arbetskö
| Område | Status |
|---|---|
| B5 COLOR READABILITY LAB II | AUTHORIZED / HORIZONTAL COLOR WINDOWS; slutleverans ej observerad vid snapshot |
| B3C former | Godkänd spelbar arbetsreferens, ej produktgodkänd |
| B4D | Scoped matched regression pass, färgspill kvar, ej färgval |
| WT-TIMING-001 | OPEN, HEALTH ej auktoriserad |
| Godsvagnar | Nuvarande grafik otillfredsställande; H9/BALANCED referenser; exakt/adaptiv linje stängd |
| ROM DEVELOPMENT / produktintegration | Spärrad |
| Oberoende slutverifiering | Återstår för aktuell kandidat |
| PAL/E10/LAB IX/main merge/release | Ej auktoriserade |

## B5 bindande scope
Order https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7716098263 . MAIN III; RAILWAY GRAPHICS enda aktiva utvecklingsmandat. B3C fryst kontroll; B4D färgkomparator. A: rött båda bomlägen/station/perrong, grå räls. B: grå öppna bommar och stängda stolpar, röda stängda tvärarmar och station/perrong, grå räls. C: grå station/perrong/öppna/stolpar/räls, röda stängda armar. A/B/C ej slutligt val. Ingen felaktigt röd räls eller oavsiktlig cargo-/ägarfärg, former låsta. Om selektiv färg misslyckas: visa enklare palettalternativ eller B3C, separat användarbeslut; ingen automatisk B6.

Gate A: exakt basrebuild, aktuell toolchain och faktisk SMOKE_PASS, per-rad/per-lager färgorakel och beam deadlines för öppet/stängt, båda lägen, station, dynamiska vagnar. B3C statiskt 73/72c inkl WSYNC; B4D 68 COLUPF writes/136 rader, even PF1/PF2 CL10/31 mot -11/10. Öppen y104 kan kräva sex färgväxlingar (min 18c stores); stängd y108 kan i rent fall kräva två (min 6c). Hypoteser, inte legal schedule. Mät laddningar, restore, liveness, previous/next, spill, faktiska konflikter.
Gate B: actual native mid-scanline probe eller dokumenterat avgränsat schedule failure + native negativa kontroller. A→B→C. #12/#24/#03/#08, #07/#14, persistence, preloaded regs och lokal specialisering; #17/#18/#19 villkorat. Inte ny global renderer eller bred bandfärg som PASS.
Gate C: bästa trovärdiga kandidat, riktig spelbar native full board/normal-speed, skyddade pixlar och rå RGB/hue-orakel; både bompositioner 66/72 och båda lägen, station, täta vagnar, överlapp, rörelse, timer/RAM/ROM/stack/bus. Sikta 10800 matchade checkpoints, >=3min autentisk TIA-video. Separera fixture och vanlig gameplay; redovisa unmatched, spill och kostnader. Om misslyckad grind: stopp/konkreta val, ingen promotion.

## ROM-kedja (alla 16384 byte NTSC F6; hash i 06)
- DOTTED COMBINED: spelkompatibel forskningsbas, för tung horisontell räls, grövre vagngrafik.
- SINGLE ROW: vald rälsreferens, 72 bank0-tabellbyte. PHASE 88 byte ej vald.
- B1: station B + perrong, 1 byte från B. Användaren godkände B1 station/perrong.
- B2: sju tabellbyte, randig bom, konstnärligt underkänd; teknisk comparator.
- B3C: solid bom genom odd-row OR-composition, 207 bank0-byte inkl kod. Godkänd form, gold standardfärg; 10800/10800 matchade arkiverade checkpoints, 1793/1800 normala raster, 778/779 matchade synliga RGB-par (en omatchad), 158/158 forcerade overlap. 8/8 event-handler fixtures; vanlig closed66 passage ej visad. 3 min autentisk video.
- B4D: 178 bank0-byte, röda bommar/station och huvudsakligen grå räls, verkligt spill. 779/779 och 158/158 efter färgnormalisering, inte färgpass. 3240/10800 checkpoints, 540/540 normala raster i prefix; 7560 saknas. 30s video. Inte ny accepterad bas.

## Öppet fel WT-TIMING-001
Registrerat 7710821534: 6 abnormal worst_duo (263,265,267,271,278,316) + route6 335 scanlines, en TIMINT=true observation, solo600/600 normal. Samma i B1/B2/B3C matchade prov; B4D:s korta prefix re-kvalificerar inte dessa. Timerflagga är inte antal överträdelser; fixtures inte naturfrekvens. Efter färgbeslut rekommenderas separat HEALTH-mandat för reproduktion/diagnos/reparation, bevara originaltimers och spelregler. Ingen tyst förlängd blanking. Fullständig WCET, fysisk TIA och oberoende slutverifiering kvarstår.

## Nästa beslut
Granska B5-art, faktisk färgseparering och regressionsomfattning. Användaren väljer färg eller enklare palett. Därefter separat HEALTH om auktoriserat. Senare vagnläsbarhet endast materiellt ny metod och nytt scope. MAIN granskar inga automatiska steg. Nuvarande projektstatus NO_PROMOTION.
