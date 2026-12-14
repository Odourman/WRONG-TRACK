# 02 | Current Project State
Version 2026-12-15 / HEALTH AUTHORIZED. Kontrollerad mot live issue #2, main och overlay-gren. Snapshot ej ny fasorder.

## Aktiv arbetskö
| Område | Status |
|---|---|
| Aktivt utvecklingsmandat | HEALTH DEEP TIMING & RESOURCE RECOVERY; https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717932546 |
| B5 COLOR READABILITY LAB II | CLOSED / GAME_COLOR_CONTRACT_FAIL |
| ADAPTIVE SPRITE OVERLAY LAB I | CLOSED / PARTIAL_NATIVE_TECHNIQUE_PASS / NO_QUALIFIED_GAME_OVERLAY |
| B3C | Fryst spelbar arbetsreferens, godkända former, guld tills vidare; ej produktgodkänd |
| B4D / B5 GRAY | Färgkomparatorer, ej slutgodkända |
| WT-TIMING-001 | OPEN, kausal diagnos och minimal reparation auktoriserad |
| WT-OVERLAY-001 | Negativt kontrollfel i underkända GAME TRY/HUD; inte i B3C |
| Godsvagnar | Otillfredsställande; H9/BALANCED referenser; exakt/adaptiv linje stängd |
| ROM DEVELOPMENT / produktintegration | Spärrad |
| Oberoende slutverifiering | Återstår för aktuell kandidat |
| PAL/E10/LAB IX/main merge/release | Ej auktoriserade |

## Avslutad B5
Order 7716098263, handoff 7716478858, MAIN-stopp 7716585264. Sex isolerade nativeprober,126 rader exakt geometri och färg. A max6/6, B2/2, C0/4 färgväxlingar per rad öppet/stängt; H1 högra PF2 CL85 mot76 med geometriavvikelse; H2 sex extra rader. Ingen selektiv spelbar färg-PASS. Gray ändrar endast bank0 $001A $2A->$08; 10800/10800 checkpoints,1793/1800 normala raster,779/779 globala RGB-transformer och158/158 forcerade överlapp. Globalt PF färgbyte påverkar även vagnarna. Inte nytt slutligt färgval.

## Avslutad OVERLAY I
Order 7716961080, handoff 7717435487, MAIN-intake https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717583614. A0–A7, 13 isolerade prober,1950/1950 full-band RGB mot korrigerat orakel. A7 syntetiskt. A1 fulla P-armar; A2 missiles; A3 lampor; A4 spatial Blinds; A5 tidsdelning; A6 kombination; A7 adaptivt. Båda spelprototyper endast ensidig fyra-pixels röd missildetalj; 1395/1395 hash-membership i separata injicerade epoker, inte matchad gameplay. 10800/10800 sampled state/guards/SP; 1751/1800 normala raster vardera,42 nya 263-line observations vid samma index. Underkända. MAIN CRC båda ZIP,521/521 manifest,70/70 råhashar,452/452 Core entries identiska mot full,3/3 analyser byteidentiska; ej nya nativekörningar. WT-OVERLAY-001 registrerat. Hypotes: delad GateCheck/dispatch +3 nominella cykler på ordinarie icke-gränsrad; rotorsak ej bevisad. Dispatch-only ROM finns, ej full regression. Begränsat detaljflimmer var tillfälligt experimentundantag och upphör. Ingen ny B6/A8 eller automatisk grafikiteration.

## ROM-kedja (alla 16384 byte NTSC F6; hash i 06)
- DOTTED COMBINED: spelkompatibel forskningsbas, för tung horisontell räls, grövre vagngrafik.
- SINGLE ROW: vald rälsreferens, 72 bank0-tabellbyte. PHASE 88 byte ej vald.
- B1: station B + perrong, 1 byte från B. Användaren godkände B1 station/perrong.
- B2: sju tabellbyte, randig bom, konstnärligt underkänd; teknisk comparator.
- B3C: solid bom genom odd-row OR-composition, 207 bank0-byte inkl kod. Godkänd form, gold standardfärg; 10800/10800 matchade arkiverade checkpoints, 1793/1800 normala raster, 778/779 matchade synliga RGB-par (en omatchad), 158/158 forcerade overlap. 8/8 event-handler fixtures; vanlig closed66 passage ej visad. 3 min autentisk video.
- B4D: 178 bank0-byte, röda bommar/station och huvudsakligen grå räls, verkligt spill. 779/779 och 158/158 efter färgnormalisering, inte färgpass. 3240/10800 checkpoints, 540/540 normala raster i prefix; 7560 saknas. 30s video. Inte ny accepterad bas.

- B5 GRAY: ett globalt färgbyte, jämförbar teknik men ingen accepterad ny palett. H1/H2 underkända.
- A3 GAME TRY/HUD: 621/669 ändrade bank0-byte, underkända (42 extra rasteravvikelser vardera).

## Öppet fel WT-TIMING-001
Registrerat 7710821534: 6 abnormal worst_duo (263,265,267,271,278,316) + route6 335 scanlines, en TIMINT=true observation, solo600/600 normal. Samma i B1/B2/B3C matchade prov; B4D:s korta prefix re-kvalificerar inte dessa. Timerflagga är inte antal överträdelser; fixtures inte naturfrekvens. Aktuell HEALTH-order auktoriserar reproduktion/diagnos/minsta reparation från exakt B3C och resursmätning; bevara originaltimers och spelregler. Ingen tyst förlängd blanking. Fullständig WCET, fysisk TIA och oberoende slutverifiering kvarstår.

## Öppet negativt kontrollfel WT-OVERLAY-001
A3 GAME TRY/HUD: båda 49/1800 icke-262, inklusive exakt samma 42 nya 263-linjersobservationer (solo17, route6 6, worst_duo19). B3C 7/1800. Endast kandidaterna berörs. Flyttad förberedelse till HUD ändrade inte avvikelserna; undersök gemensam GateCheck, specialrad, init/position och Finish med separat diagnostik. Diagnostisk ablation auktoriserad i HEALTH; ingen reparation eller integration av overlay-ROM.

## Nästa beslut
HEALTH aktiv enligt https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717932546. G0 exakt rebuild, smoke och instrumentering; G1 reproduktion/kausal diagnos/minsta timingreparation; G2 mätbar semantikbevarande CPU/RAM/ROM-återvinning; G2b overlay-negativ diagnostik; G3 riktad och naturlig regression, handoff. Vid blockerare PARTIAL/HOLD. Nästa beslut efter MAIN-intake: separat oberoende VERIFICATION eller ny avgränsad grafikorder endast vid materiell vinst och separat auktorisation. Ingen automatisk återstart. NO_PROMOTION.
