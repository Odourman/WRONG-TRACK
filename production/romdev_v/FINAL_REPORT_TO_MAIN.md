# WRONG TRACK! ROM DEVELOPMENT V — slutrapport till MAIN

Datum: 2026-12-02  
Disposition: **tekniskt verifierad kandidat, produktgodkännande spärrat hos MAIN**  
Ingen merge eller integration till main har utförts.

## Kandidatidentitet

- ROM: NTSC, Atari 2600, F6, 4 × 4 KiB, exakt 16 384 byte, ingen cartridge-RAM.
- SHA-256: `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`
- Korrigerad kernelbas: `production/romdev-v-hud-oracle-20261201`, commit `f778c0d468a2a7ddce8b43318c5b3225f4693d2d`.
- Test-oraclekontroller: `production/romdev-v-followup-20261202`, commit `0504524be571d7c8be431cd99d55995f810b0e82`.
- Media addendum: `production/romdev-v-media-20261202`, commit `e94512bb31f917d395800636989582b104d31890`.
- ROM V-binären matchar exakt commitidentiteten i native DASM-bygget. Spelets assemblerkälla ändrades inte efter ROM IV utöver HUD-kernelkorrigeringen. Testverktyg och paketering ändrades separat.
- P5a, ROM III och ROM IV-referensbinärer har inte ändrats.
- ROM Development III, IV, P5a och V förblir åtskilda. Ingen produktrelease eller MAIN-acceptans påstås.

## Körningar och paket

- Riktad slutverifiering: [GitHub Actions 46784828980](https://github.com/Odourman/WRONG-TRACK/actions/runs/46784828980) — **grön**.
- Medie- och ZIP-tillägg: [GitHub Actions 46786570170](https://github.com/Odourman/WRONG-TRACK/actions/runs/46786570170) — **grön**.
- 100 000-bildruters och agentkampanj: [GitHub Actions 46777869508](https://github.com/Odourman/WRONG-TRACK/actions/runs/46777869508) — emulator- och agentstegen passerade; hela arbetsflödet blev rött i den då felaktiga globala färg-orakeln. Den falska positiva orsaken har sedan rättats, och riktade slutkontroller kördes grönt.
- [Komplett ROM V-artefakt och rå evidens](https://github.com/Odourman/WRONG-TRACK/actions/runs/46784828980/artifacts/15559441386), artifact SHA-256 `f6f86102f563e40aa5622dcededba8606a9cc1ffa3f3494c21405575f4b5ef53`.
- [Komplett paket med grafikdemonstration](https://github.com/Odourman/WRONG-TRACK/actions/runs/46786570170/artifacts/15558149099), artifact SHA-256 `4f1b55b1a0d638dfff7cd8bb501be1b494e029ab651e99ea826a65d4d57da740`.
- Inuti medietillägget: `WRONG_TRACK_ROMDEV_V_COMPLETE_PLUS_MEDIA.zip`, 255 100 231 byte, SHA-256 `45ffe5962b40712f74a8206bd8098c833abbcdf896b139ccbd0186dfc`.
- Ren spelardistribution: `WRONG_TRACK_ROMDEV_V_PLAYER.zip`, 3 698 byte. Innehåller endast ROM V-binären, spelarinstruktioner och checksummalista.

Actions-artifacten har 90 dagars giltighet från 2026-12-02. Google Drive-mappen innehåller denna slutrapport. Binärer och stora evidenspaket kunde inte kopieras till Drive från den här körmiljön; GitHub-artifactlänkarna är därför de faktiska nedladdningsplatserna för ROM, video och ZIP.

## Huvudresultat

### Bankfel och visuella kartor

- ROM III-negativkontrollen körde 12 000 aktiva bildrutor. Oberoende rå RGB-kartkontroll identifierade **3 227 aktiva bildrutor med felaktig spelkarta** (titel/Game Over-karta under aktiv spelstatus). Testet misslyckades som förväntat.
- ROM V körde 20 000 aktiva bildrutor genom kart-orakeln: **0 stabila kartfel**. Alla stabila rutor visade spårgrafik som matchar aktiv bank; bank 0 visades 16 560 gånger och bank 1 3 440 gånger. Den första bildrutan efter scenbyte behandlas som övergångsbild, därefter måste stabila rutor uppfylla kartkravet.
- ROM IV:s och ROM V:s riktade 12 000-bildruters körningar använde samma joysticksekvens, SHA-256 `ac5684301a8923deda9f2496a2ecf1b734d1c78c222a4326459e381119241f75`. Bank-, nivå-, leverans-, krasch-, poäng- och starttillstånd matchade.
- ROM IV:s exakta RGB-kontroll fångade lokets gula färg i HUD i 3 534 av 12 391 råa bildrutor, sammanlagt 543 120 pixlar. ROM V: **0 rutor / 0 pixlar**. Orakeln skannar övre HUD y=0–35 och hela nedre gränsområdet y=184–223. Negativa tuple-kontroller avvisar bland annat RGB(136,93,52) och RGB(52,51,227).

### Longplay, ljud och gameplay

- Faktisk ROM V-inspelning: **20 088 råa emulatorrutor, varav 20 000 aktiva**, 60 fps, cirka **5:35**, med TIA-ljud. Ljudet innehåller 10 531 920 samplar vid 31 440 Hz mono.
- Nivå 1–9 nåddes och spelet fortsatte på nivå 9. 16 legitima banåterställningar på nivå 9 registrerades; noll Game Over.
- 74 leveranser: 72 säkra, 2 riskfyllda. Två leveranser använde tre vagnar. Två kollisioner registrerades. Högsta poäng under körningen: 960.
- Kart-orakeln analyserade samtliga 20 000 aktiva råa emulatorbilder. HUD-orakeln och objektmaskerna kördes på samma ROM-identitet.
- Medieartefakten innehåller longplay med ljud, riktad HUD-gränsjämförelse IV/V, risk- och kollisionssekvens, 90 sekunders förstorat tåggrafikklipp samt kontaktkarta från 30, 60, 90, 120, 180, 240 och 300 sekunder.
- Kontaktkartan granskades visuellt: tåget är synligt i rörelse på båda spelkartorna och flera spårpositioner; inga menybilder eller synliga HUD-överlappningar förekommer i de sju stickproven. Hela videon visades inte mänskligt ruta för ruta. Samtliga råbilder i verifierade körningar analyserades däremot maskinellt.
- Ingen mänsklig joystickspeltestning genomfördes. Agentkörningar och visuell stickprovsgranskning ersätter inte mänsklig bedömning av spelglädje.

### Agenter och unika joysticksekvenser

100 000-bildruterssteget och agentsteget passerade för ROM med exakt SHA ovan. De sju profilerna hade sju olika input-only SHA-256-värden; ingen av sekvenserna var byteidentisk:

| Profil | Input SHA-256 | Leveranser (säker/risk) | Kollisioner | Game Over | Högsta nivå |
|---|---|---:|---:|---:|---:|
| Nybörjare | `100f6c50f6a694d068b135077ebcf1376632f6d3342ba66fd74b9c3836d80e85` | 27 (23/4) | 10 | 3 | 4 |
| Försiktig | `56714c2779ab40322d7a822c854db0818fdb1b287cf5d948bba8ea90691cfa4d` | 46 (46/0) | 0 | 0 | 9 |
| Aggressiv | `11548a61c5d1180e4cd19b90c3b8c838a4879d0d6cc761f75c00b53f02c54c45` | 30 (0/30) | 14 | 4 | 3 |
| Expert | `a781d445bb27bc6bc1727423bc8416f2a37fe69dd4ae39c26555b2118ddda30b` | 43 (41/2) | 2 | 0 | 9 |
| Strategisk | `fe40d38301a2e9c0be51c25f8201b9c1db0023d1808f4b3f06d3c056caa4bfb9` | 35 (35/0) | 3 | 1 | 9 |
| Slumpmässig | `da4f7a0952e757ce349f19b2637ba66dcd66ac6a6162f686f32282e2e0e6d16d` | 15 (8/7) | 14 | 4 | 3 |
| Adversarial | `4cdd3d3666b8beefc5c8d919508f77b45e0c58aa17dede921baa03f4f81bc06c` | 4 (0/4) | 34 | 11 | 1 |

Profildata visar tydligt olika beteenden. Den försiktiga strategin kan överleva och nå nivå 9; aggressiva och adversariala profiler tar risker och förlorar liv. Ingen gameplay-balansering infördes i V, enligt kampanjens avgränsning.

### Naturliga kollisioner med bakre vagnar

Riktade naturliga sökningar över flera seeds, bomfaser och fullastade tåg gav inga observerade kollisioner med vagn 2 eller 3. Tidigare joystickmaterial gav också bara lok- och första-vagnskollisioner. RAM-injektion på oförändrad kollisionskod kunde trigga samtliga fyra interna kollisionstyper, men är diagnostik och räknas inte som naturligt spelande.

Slutsats: senare vagnar följer historikspåret och passerar samma begränsade bom-/hinderfönster efter de främre objekten; detta gör naturlig senare-vagnskollision sällsynt i de testade seed/fasfönstren. Testerna bevisar inte att det är omöjligt. Ingen kollisionsregel ändrades. Naturlig täckning av vagn 2/3 återstår som begränsning.

## Resurs- och timingbudget

| Resurs | Uppmätt / byggd status |
|---|---|
| ROM | 16 384 byte, fyra separata 4 KiB F6-banker |
| Cartridge-RAM | 0 byte |
| RIOT RAM | 128 byte adresserbar; ingen separat cartridge-RAM |
| Stack | Minsta observerade SP=$FB, alltså 4 bytes stackdjup |
| NTSC raster | 262 scanlines i samtliga 20 088 longplayrutor och 12 391-ruters riktad körning; 100 000-frame steget rapporterade 262 i samtliga rutor |
| CPU | Högsta uppmätta avslutade instruktioncykler/frame i longplay: 18 614 |
| VBLANK-timer | Minsta observerade värde: 21 |
| Overscan-timer | Minsta observerade värde: 4; marginalen är liten men inga timingfel rapporterades |
| HUD-gräns | Faktiska TIA-skrivningar för GRP0/GRP1/ENAM0/ENAM1/PF0/PF1/PF2 observerades; boundary timing kontroll PASS |

Gränskontrollen fångar faktiska TIA-skrivningar och verifierar att tåggrafik rensas före HUD. ROM-källan har inte justerats ytterligare efter denna kontroll.

## Tidigare fynd och disposition

| Fynd | Status |
|---|---|
| WT-VIDEO-001: ROM III visar menybankar under gameplay | **Åtgärdat i V; negativ kontroll upptäcker felet.** |
| WT-VIDEO-002: identiska eller duplicerade agentsekvenser | **Åtgärdat i verifieringskampanjen; 7/7 unika hashvärden och skilda beteenden.** |
| WT-VIDEO-003: säker väg kan nå nivåtaket utan livsförlust / riskbalans | **Kvar som designbegränsning; säkert spel är möjligt. Riskprofil och expert är distinkta. Ingen balansering ändrades inom denna korrigeringsorder.** |
| WT-VIDEO-004: tågsilhuett, vertikal sträckning och missile-vagnar | **Delvis verifierat; V bevarar ROM IV-grafiken och levererar förstorat gameplayklipp. Full subjektiv grafisk acceptans tillhör MAIN.** |
| WT-VIDEO-005: README och spelarinstruktioner | **Delvis uppfyllt; kontroller, scoring, liv, stationer, progression, reset och high score framgår av README/player ZIP. Full mänsklig kontrollgenomgång återstår.** |
| WT-VIDEO-006: HUD-spriteöverlappning | **Åtgärdat; ROM IV negativ = 543 120 exakta gula pixlar, ROM V positiv = 0.** |
| WT-TEST-001: falska positiva RGB/offset/reset-orakel | **Åtgärdat för denna suite; exakta RGB-tuple-kontroller, faktisk pixelbild, transition-aware bank reset och spelplansgrind.** |
| WT-TIMING-001: cykel-/rastermarginal | **Åtgärdat inom uppmätt NTSC-scope; samtliga normala rutor 262 scanlines och boundary timing PASS. Overscan-minimum 4 är snävt.** |
| WT-PACKAGE-001: gammal ROM i spelardistribution | **Åtgärdat; ren ZIP innehåller exakt ROM V, README och SHA-256-lista.** |
| Kollisioner med vagn 2/3 | **Öppet: inga naturliga träffar observerade efter riktade seeds/faser; RAM-injektion endast diagnostisk.** |

## Öppna begränsningar och MAIN-beslut

- Fullständig mänsklig 5:35-visning ruta-för-ruta och mänsklig joystickutvärdering utfördes inte. Maskinell analys omfattade samtliga bildrutor; sju longplaystickprov granskades visuellt.
- Naturliga kollisioner med andra/tredje vagnen har inte påvisats.
- Tågets och missile-vagnarnas visuella kvalitet ska godkännas av MAIN utifrån levererad showcase.
- Övergångsbild efter scenbyte exkluderas från stabil karta-orakeln; därefter kontrollerades alla 20 000 aktiva frames.
- Slutlig produktacceptans och releasebeslut tillhör MAIN. Kandidaten är inte markerad releasegodkänd.

## Reproducerbar byggning

Från källkodens repository:

```sh
DASM=/path/to/dasm bash production/build.sh
python3 tools/build_romdev_v.py /path/to/dasm
```

Byggningen kontrollerar den exakta 16 KiB ROM-identiteten, F6-banker, resetvektorer och source mirror. Se README.md för kontroller, poängsystem och progression.
