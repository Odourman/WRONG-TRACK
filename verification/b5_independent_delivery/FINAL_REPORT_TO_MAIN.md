# WRONG TRACK! – INTEGRATED ARCHITECTURE VERIFICATION I
## Slutlig oberoende rapport till MAIN

**Disposition: INTEGRATED_VERIFICATION_PASS_WITH_LIMITATIONS**  
**Tekniskt fryst verifieringsobjekt, inte produktgodkännande. Q4-soft produktbalans är fortsatt öppen.**

### 1. Mandat, fryst identitet och proveniens

- B5 testad commit: `54ca72f71fe5cb3f62ef4d2bf2ea4e6f710e6a15`.
- SHA-256: `781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48`; exakt 16 384 byte, NTSC, F6.
- Native DASM 2.20.14.1 reproducerade ROM byteidentiskt. Godkänd gemensam toolchain V1, arkiv SHA-256 `b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b`, X11-helper SHA-256 `9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37`; faktisk SMOKE_PASS med original bootstrap. Stella 6.7.1, Gopher2600 v0.55.0; CI Gopher source commit `184aea439dee407b67d3889501259b09d1a2731f`. Native DASM binär SHA-256 `cfb23732297a4fe1c8d4a78d44206037d97733aedb2772503bbf029a4aa91291`.
- Källor: MAIN:s arbetsorder, [forskningsrapport](https://github.com/Odourman/WRONG-TRACK/blob/748261f2aacee0281dee133acd5e8314274a66f3/research/final_convergence/FINAL_CONVERGENCE_REPORT.md), [evidensindex](https://github.com/Odourman/WRONG-TRACK/blob/748261f2aacee0281dee133acd5e8314274a66f3/research/final_convergence/FINAL_EVIDENCE_INDEX.md), [ursprunglig 48-matris](https://github.com/Odourman/WRONG-TRACK/blob/748261f2aacee0281dee133acd5e8314274a66f3/research/final_convergence/SOLUTION_MATRIX_48_CONVERGENCE.md), tidigare AP3 [rapport](https://github.com/Odourman/WRONG-TRACK/blob/14ba0b9420ec11c37f29fd1eb1d6d7165e5ce3c2/verification/presentation_ap3_delivery/FINAL_REPORT_TO_MAIN.md), [balansrapport](https://github.com/Odourman/WRONG-TRACK/blob/4d2cd910dee3bb5d594b7bddb37c765d9ac11257/verification/balance_i/FINAL_REPORT_TO_MAIN.md). AP3:s native resultat återanvänds som historisk evidens, inte nytt AP3-test.
- Sju ursprungsarkiv och 564 manifestposter kontrollerade. Research ZIP SHA-256 `2781c1642dc6e8c32cd4cfb3c3d494ad14e11a1bfbce3ccbac9bdc6c9df90339`. Alla ursprungs-ROM:er oförändrade. Separat verification-branch; inga ändringar i fryst produktionskod, ingen PAL eller promotion.

| Referens | Byteavvikelser i bank 0/1/2/3 jämfört med B5 |
|---|---|
| B4 | 0 / 0 / 19 / 19 |
| B1 | 549 / 372 / 19 / 19 |
| G2K | 864 / 687 / 41 / 41 |
| G2 | 933 / 756 / 41 / 41 |
| G1T | 1083 / 912 / 41 / 41 |

B5:s gameplaybanker är identiska med B4. B5-korrigeringen avser initialisering i titel/Game Over. B1 är timingreferens, inte produktionsfallback som verifieraren väljer. Per-bank SHA, tabellidentiteter och referenshashar i `intake.json`, native listings/symboler och build-loggar i `build/`.

### 2. Metodik och oberoende

Egen regelmodell från fryst källkod och dokumenterad Q4, egna positiva/negativa tillståndsfixturer, ny naturlig controllerreplay, oberoende bild- och ljudorakel. Tidigare kvalificerad rasterinstrumentering samt statisk CFG-/kernelmetod och avgränsad C-6502-tolkningskärna återanvändes och anpassades till B5. Inte en egen emulator. B4 reproducerar exakt historisk negativ signatur; nya riktade kontroller påvisar också initialiseringsfelet. Det första försöket med stock-debugger cold/reset gav fragmenterade kommandon; loggar bevarade men **inte** räknade som PASS. Korrigerade CI-fixturer körde verkliga panelhändelser. Grafavkodning testad i separat diagnostisk ROM som kopierar den exakta rutinen och omgivande tabeller, inte i ändrad B5.

### 3. Nya faktiska kampanjer (B5)

| Profil | Aktiva frames | Resultat |
|---|---:|---|
| pv-nine | 14500 | PASS |
| strategic | 8500 | PASS |
| cautious | 12500 | PASS |
| random | 18000 | PASS |
| pv-nine med RESET | 14500 | PASS |
| Summa | 68000 | PASS |

53 500 aktiva + 56 184 uppmätta kompletta rasterframes i första kampanjen, ytterligare 14 500 aktiva + 15 769 kompletta i RESET. Totalt 71 953 uppmätta frames, alla 262 linjer; VBLANK 35 i replay. Ny regelmodell: 56 228 + 15 780 tillståndsövergångar, 1 911 752 + 536 520 = 2 448 272 fältkontroller, noll avvikelser (räknaren omfattar warmup-övergångar). Spritepixelkontroller 7 561 144 + 2 076 424; HUD 1 920 345 + 530 670; pixelorakel för resultatskärm 40 335 360 + 18 616 320. Noll rapporterade pixel-, HUD-, positions-, guard-, score-, fas-, historik-, leverans- eller rasterfel. Första kampanjen: 77 säkra, 48 riskleveranser, 43 krascher, 13 Game Over. RESET-kampanjen: ytterligare 5 säkra, 23 riskleveranser, 20 krascher, 6 Game Over. Båda kartor, alla nio nivåer, 12 växelalternativ över kampanjen. Laststorlek 0–3 förekommer; naturliga leveranser omfattar last 1/3, last 2 verifieras i riktade emulatorfixturer. Inga påvisade klipp-/ghost-/försvinnandefel i kontrollerade spriteområden; ingen påstådd global fullständig pixelbevisning för varje möjlig input.

CI [47933594611](https://github.com/Odourman/WRONG-TRACK/actions/runs/47933594611): B5 SUCCESS; B4 förväntat FAILURE (23 000 aktiva, 360 HUD-fel, 280+80). CI [47934482437](https://github.com/Odourman/WRONG-TRACK/actions/runs/47934482437): 15140/15140 riktade B5-kontroller PASS, 15116/15140 B4 (24 start/omstart/RESET-glyffel). B5 23 622 748 instrumenterade steg. 1404 leveransfall, 16 injicerade kollisioner, kallstart från alla F6-banker, verklig FIRE och RESET i titel, gameplay, explosion och Game Over. 9999-mättnad och BEST-bevarande, nivåtak, UI och bankmapping. B4 negativ signatur detekteras utan waiver. Historiska ROM III/IV/V/VI-data omprövade från tidigare verifieringsrapporter och loggar: III 3231 felkartframes; IV 543120 gula HUD-pixlar/3410 klippframes; V parity 550 klippframes vs VI 0; V riktad negativ 3410 klippframes och 145824 klippta pixlar. Inte nya exekveringar av äldre ROM:er.

### 4. Graf, pekare, bankstruktur och kollisioner

Separat actual Gopher-diagnostik: 384/384 giltiga nodvärden, next och alt korrekta; 512/512 stackåterställningar. 128 utomdomänfall 192–255, 76 next != FF; alt FF. **WT-B5-IV-001**: nodavkodaren saknar explicit gränskontroll utanför sitt definierade 192-nodsområde. Alla giltiga övergångar stannar i domänen, inklusive init/level reset; ingen naturlig tillståndsväg utanför domänen funnen. Defensivt förbättringsförslag (ej auktoriserat här): explicit bounds check, eventuellt i diagnostisk variant först; mät resurskostnad.

Bank0: 68 nåbara noder, 71 riktade kanter, 193 mittlinjeceller/196 geometriska länkar; alla finns i faktiskt ROM-PF, inga falska mittlinjelänkar; 40 extra markeringsceller separerade från rälsen. Bank1: 66 noder/69 riktade kanter, 185 mittlinjeceller/188 länkar; den äldre dubbelrälsen har 122 mittlinjeceller som inte är tända, varav 118 direkt intill och fyra inom två celler. Enkelmittlinje-oraclet är därför inte ett fullständigt formellt korridorbevis för bank1; faktiska kartpixlar och controllerövergångar passerar. Omvägen i bank0 för säker retur förlängd från 3 till 7 noder enligt forskningsreferens. Båda layoutbanker och alla tre godspositioner/stationer nåbara. Pixelgraf och logik överensstämmer för den nya enkla rälsen; äldre bankens visuella detaljkorridor och mänskliga tolkning återstår.

V03: konservativ BFS i (7-nodshistorik, destination, fas, last, immunitet). Obegränsade liv; valfri växel/gate, gate antas kunna vara stängd även när verkliga klockan förhindrar det. Leveranslast avlastas före kollisionskontroll; level reset representeras via starttillstånd; pause är stutter; immunity räknas ned enbart aktiva uppdateringar. Bank0 1104 tillstånd/1126 kanter; bank1 1088/1110. Per karta möjliga: 2c/lok, 8a/lok, 8a/vagn1. Omöjliga: 2c/vagn1,2,3 och 8a/vagn2,3. Totalt 6 möjliga och 10 onåbara klasser. Båda outer/lok bevittnade i första kampanjen. Ny CI [47935862432](https://github.com/Odourman/WRONG-TRACK/actions/runs/47935862432), utan RAM-injektion: risk_always t2680 map0 gate/vagn1, t3968 map0 gate/lok; novice_120701 t5360 map1 gate/vagn1, t6912 map0 gate/lok, t8080 map1 gate/lok. 11/11 assertions PASS. Därmed samtliga 6/6 naturliga klasser och separat 16/16 injicerade klasser i riktade fixtures. Omklassificera V03, ändra inte spelregler för strukturellt onåbara fall.

### 5. Timing och resursmarginal

Statisk kontextkänslig CFG 5567 noder, 6006 kanter, två nästlade JSR, SP FB; bankväxling $F045 LDA $FFF6,X och gemensam fortsättning $F048, stackfria hopp ClearPresentation/CaptureCrash m.fl. B1BANK:s särskilda cross-bank-reserv används inte i B5. Samtliga kallstartsvägar från fysiska F6-banker bekräftade i faktisk emulator. F9 stackguard A5, SP FB observerad. $80/$81 två extra byte relativt G2K; inte fria. Konservativa potentiellt döda kodbyte 46/46/1281/727; inte auktoriserad ROM-resurs. Full RAM-åtkomsttabell arkiverad. 568/552 giltiga edge-fas-kombinationer, X20..124 och Y7..39; synliga indirekta spritepekare korsar inte pages, högsta explosion-index $FFF0 under hotspotområdet. FontRevLow kan korsa page i HUD-byggandet; räknas i den avgränsade CPU-modellen. Reachable branch page crossings finns i CFG-JSON.

63 statiska WSYNC→WSYNC-vägar i fyra banker, max75 c inklusive WSYNC; gameplay SRow 71/74/66/72, slack 5/2/10/4. Inga överträdelser av det konservativa PF-fönsteroraclet. Faktiska TIA-skrivfönster registrerade i nya RESET-run [47936358785](https://github.com/Odourman/WRONG-TRACK/actions/runs/47936358785): 24 563 238 skrivningar, 316 grupper (bank, PC, register), min/max color clock och scanline i `tia_write_windows.json`. Boundary writes GRP0/1, ENAM0/1, PF0/1/2 vid scanline208, klockor -59,-50,-41,-32,-23,-2,19. Detta är mätt emulatortiming, inte oscilloskop eller fullständig analog latch-bevisning.

Avgränsad C-6502 replay: B5 24474 observerade tillstånd, 807642 fält, 17255 glyfbyte, noll avvikelser; max 2044 c för Update+HUD+Audio inkl JSR. B1 samma trace-test max1934 c, 17 Sfx-avvikelser mot B5-oracle förväntade avsiktliga skillnader (B1 saknar B5 level cue; inte B1-regressionsfel). Ny stressmatris 15516 konstruerade tillstånd, 512028 fält och 77580 glyfer, noll avvikelser; max 2096 c = Update608+HUD1365+Audio123, L3 riskleverans last1, Delivered2, score9998, FIRE, blinktid1. Riktad faktisk Gopher CI [47936935631](https://github.com/Odourman/WRONG-TRACK/actions/runs/47936935631) 14 fall L3..9/score9998 eller 9999, 112/112 kontroller, INTIM2 samtliga, SP FB. Exempel odd score9998 är diagnostiskt och inte naturligt nåbar poäng. Naturlig gameplay min overscan3, B1 min4, blank18. **WT-B5-IV-002**: mindre reserv än tidigare uppmätt; ingen overflow. Global WCET kräver fullständig input-/state-/RIOT-fas-/TIA-pathbevisning. Statisk enumerering och avgränsat stresstest är inte global WCET. Rekommendera inga nya per-line instruktioner eller frigivning av stack/RAM; fysisk NTSC-test och separat resurskvalificering före promotion.

### 6. Balans och Q4-soft

Kvoter L1..9 3,3,3,4,4,5,5,6,6; L1–2 en kredit per leverans; L3–9 laststorleken. Bomvärden 128,124,120,116,112,108,100,92,84. Score min(9999, score+10*c²+10*c*risk), BEST sessionmax, nivåtak9. Oberoende emulatororakel och 1404 riktade fall verifierar dessa regler inklusive mättnad och bankväxling. Cautious 12500 aktiva frames, 42 säkra leveranser, noll krascher, når L9 och fortsätter på nivåtaket.

144 nya modellkörningar: 6 kurvor ×4 profiler ×6 seeds 120701–120706, 24000 ticks max. Novice är en modellerad styrprofil, inte människor. Deterministiska safe/informed-repetitioner är inte oberoende slumpobservationer.

| Kurva | Säker median ticks till L9 | Informed median ticks till L9 | Novice L9 av 6 |
|---|---:|---:|---:|
| F2 | 6208 | 6368 | 3 |
| Q2 | 13600 | 6096 | 1 |
| Q3 | 10240 | 6096 | 0 |
| Q4 äldre graf | 9232 | 5088 | 4 |
| Q5 | 8224 | 4384 | 2 |
| B5 Q4 + ny graf | 9584 | 5088 | 3 |

Alla 6/6 säkra och informed nådde nivå9 utan krasch. Skillnad B5/Q4 beror på ny kartomväg; data är modelljämförelse, inte nya ROM-körningar av alla kurvor. Nybörjarprofilens resultat är känsligt för val av profil/seeds; tidigare forskning rapporterade 0/6 i en annan holdout. Inget mänskligt balansgodkännande. Produktregel Q4 fortsatt spärrad tills MAIN fattar beslut efter mänsklig testning.

### 7. Ljud, film och visuell granskning

232752 +64664 =297416 kontroller av faktiska TIA-registervärden utan avvikelse; motor varierar med fas, effektval och volym kontrolleras för pickup, switch, leverans, nivåcue och krasch, motor tyst under explosion; reset och omstart. 43+20 krascher, 28 effektframes vardera. Faktiska registerskrivtidpunkter i raw CSV. Båda filmer är faktiska emuleringsinspelningar med TIA-PCM, inte syntetiskt rekonstruerat ljud. Sample alignment enligt instrumentets warmup-trim och 524 samples/frame vid 31440 Hz; ej fysisk analog fasmätning.

| Film | Frames | Raw PCM | Aligned samples | AAC peak | Klippta AAC |
|---|---:|---:|---:|---:|---:|
| Första pv-nine | 15668 | 8215840 | 8210032 | -1.863 dBFS | 0 |
| pv-nine RESET | 15769 | 8268764 | 8262956 | -1.966 dBFS | 0 |

H264 480x672 60 fps. RESET frame12000 input 1→0 (gameplay→titel), BEST 1850→1850, riktig controlleromstart efteråt. Film SHA-256 `bd2c4380eddd546ed2348c0ba470809a8d475bd751481818dd0415b7574cc0be`. RESET-film 262.8167 s; båda fullständigt avkodade; råbildhashar och separat avkodade framehashar sparade (förlustkodad bild är inte identisk med rå RGB). Varje film 4 244 565 kontroller av förväntade räls-/markörcellers kontrast mot bakgrund, noll under tröskel; sammanlagt 8 489 130. Inga helt svarta frames. Syntetiska observationsnegativ på kopia av faktisk frame: felkarta 147 förlorade celler och en borttagen cell upptäcks. Inte ROM-mutation. Maskinell kontroll av alla videorutor och utvalda faktiska bilder. Titelskärm texttät; LVL n:r kompakt och nära kolon; lok och vagnar synliga i granskade sekvenser; äldre dubbelräls tätare; sen grå explosion diskret; lokal signal fortsatt färgberoende; SCORE/BEST läsbara i resultatskärm. Dessa är verifierarens observationer, inte mänskligt användartest. Ljudets subjektiva kvalitet ej bedömd.

### 8. Individuella problem och slutbeslut

Se `SOLUTION_MATRIX_48_B5_INDEPENDENT.csv` och `.md`: 48/48 unika ID; 7 tekniskt verifierade, 20 delvis lösta, 3 acceptabla hårdvarubegränsningar, 3 valfria designförbättringar, 10 mänskliga test, 3 fysiska test, 2 olösta (vald rutt och produktbeslut). Ingen tidigare listpunkt klassad som påvisat naturligt tekniskt fel; nya IV-001 och IV-002 avgränsade ovan.

**INTEGRATED_VERIFICATION_PASS_WITH_LIMITATIONS**. Fryst B5 behålls som tekniskt kvalificerat verifieringsobjekt inom testad domän. Ingen naturlig kritisk regression funnen. Defensiv nodgräns och overscan-reserv dokumenterade. Rekommendation till MAIN: prioritera fysisk NTSC med CRT/LCD och ljud, mänskligt blindat nybörjar-/expert-/långtidstest, bedöm Q4 och vald-ruttförståelse. För global WCET behövs fullständig bevisning; ingen fullständig fysisk TIA-latch- eller bank1-korridorbevisning. Inga ROM-korrigeringar, PAL, main-integration eller produktpromotion. Verifieraren valde testprofiler, seeds, stresskombinationer, kontrasttröskel, konservativa abstraheringar och klassificeringar själv inom mandatet; de är inte nya produktkrav. Historiska negativa ROM:er ej alla nykörda. Den naturliga longplayen har inte last-2-leverans eller varje kollisionsklass i samma film; separat faktisk replay och fixturer täcker dessa testfall. Inga simulerade påståenden ersätter människor eller fysisk Atari.

### 9. Permanent evidens och reproduktion

[Verifieringsgren](https://github.com/Odourman/WRONG-TRACK/tree/verification/b5-integrated-independent-20261207), [Drive-mapp](https://drive.google.com/drive/folders/1uLO_7YiIqa_ev_B6z591fV7pFjh-LxuP). Ursprungskod och byggproveniens, verifieringsverktyg, körloggar, rådata, negativa kontroller, videor och matriser bevaras i analysarkivet och sju separata CI-arkiv. Se SHA-256-manifest och publikationsindex. Kör CI-workflows på verifieringsgrenen; lokalt med godkänd toolchain, original bootstrap och native DASM. Analysprogram använder arkivens relativa mappstruktur under `/mnt/data` (eller anpassad rot); `independent_model.py`, `create_matrix.py`, `resource_bounds.py`, `holdout_independent.py`, `static_cfg_replay.py`, `static_kernel_replay.py`, `make_timing.py`, `timing_harness.c`, `audit_media.py`, `map_video_independent.py` och RESET-varianter. Källor från tidigare forskning behövs för referensmodeller; exakta referensarkiv identifieras i `intake.json` och forskningsrapport. Raw fixture/programfiler finns även i respektive CI-arkiv. Bevara förstaförsöksloggar som ogiltig diagnostik, inte PASS.
