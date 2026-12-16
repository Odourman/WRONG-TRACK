# 02 | Current Project State
Version 2026-12-16 / FREIGHT GAME INTEGRATION I AUTHORIZED. MAIN IV. Live order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754977062. Föregående styrpaket (historiskt): https://github.com/Odourman/WRONG-TRACK/tree/b3e1ea473d39ba99d957f8c22c81dc0be98f0e38/docs/project-governance/2026-12-15-C2-VERIFICATION.

## Aktiv arbetskö
| Område | Status |
|---|---|
| RAILWAY GRAPHICS | FREIGHT GAME INTEGRATION I, enda aktiva utvecklingsmandat: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754977062 |
| C2 | Fryst, godkänd avgränsad godsvagnsutvecklingsbas; ej produktgodkänd |
| VERIFICATION C2 | INDEPENDENT_PASS_WITH_LIMITATIONS_ACCEPTED / CAMPAIGN_CLOSED |
| HEALTH I | CAMPAIGN_CLOSED_WITH_LIMITATIONS |
| WT-TIMING-001/002 | Stängda som reparerade inom oberoende verifierad omfattning; inget globalt bevis |
| B3C / O3 | Frysta historiska referenser, inte aktiva utvecklingsbaser |
| WT-OVERLAY-001 | Diagnostisk ablation accepterad; overlay-ROM:ar fortsatt underkända |
| FREIGHT R2 | Fristående teknikprober accepterade med begränsningar; avslutad kampanj |
| B5 / OVERLAY I / EXAKT / ADAPTIVE I–IV | Avslutade; återuppta inte |
| FR1-W / FR1-H / villkorad FR1-R | Auktoriserade spelkandidater; ännu ej byggda eller godkända |
| Main merge / release / PAL / E10 / LAB IX | Ej auktoriserade |

## Frysta identiteter och faktisk status
Alla ROM 16 384 byte NTSC F6. B3C SHA256 280327cc79705c320cfc98e474462084548fcb1f9a0a21571d7889bf321a8aab commit fdddc38bc0d68931c385b37cdf1a5b249919e096. O3 SHA256 d7e923aa220c322896eec6fccbea4fa981c9125ca194a593aaba428ff88c1735. C2 SHA256 44d80f0a5d39190f93290af74d8d9e03e80001627eb6f9006f899efa26c0125b. Fryst HEALTH-leverans commit 7f767b821610c1a2410c724f307ac523c57a3e2f. Produktions-main 20e431862a82857b10c23519c4190853e09e6c1a oförändrad, historisk. Exakta länkar, arkivdelar och patch i 06.

## Oberoende slutverifiering och MAIN-intake
VERIFICATION handoff https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7754654475, commit c31fdf240547298ccb66fe07536b9598a690005a. MAIN laddade ned 34519209B ZIP, SHA256 bb0bae2ad959916e8cf2368754cc6c75643f258db0655b35ac7123489da2e49e, CRC OK,991 poster inklusive kataloger,715/715 manifest. Arkiverat nativebygge exakt fryst C2. 28/28 lokalt omräknade Git blob-ID:n matchar remote; rapport blob d3ca7a9d1f395a615bddb9a15034498155f2f3c8. MAIN räknade om 9 naturliga körningar 25791/25791 normala kompletta fall-till-fall 59736cc,23613 active/active,602 frozen/frozen,3707 inputs,666 max3/3 active starts,51 poäng16 liv,0 guardfel. Timeout3940 normala observerade men exkluderade. HEALTH29997 separat. Rå negativa kontroller O3 398 normala +1 64524cc, C1 286 normala +113 59508cc, C2 399/399 normala. MAIN återkörde 16 eventpar hostjämförelse,426/426 full consumer RAM och råfärg,22238478 clocks,325038 beam/value tuples,223224 ljudpar,16 terminal unmatched; A/A/V2 rå arrays byteidentiska. Ingen färsk nativekörning eller oberoende testkampanj av MAIN. VERIFICATION:s övriga scoped resultat accepteras: 510/510 seed/mode,512/512 FIRE,76/76 aktiva vittnen,3603/3603 aktiva intervall,3600/3600 matchade RAM, min57c nominell postguard, stack6/10. O3 283 rader i ny cold fixture vs tidigare282, annan starttid/seed. Begränsningar: miljonmålet ej uppnått, full WCET/timergränser/RAM/stack/indirect/deadline-proof, event-aligned Stella RGB/mixad PCM, fysisk konsol. Inget nytt konkret fel påvisat. C2 oförändrad och utvecklingsbas endast för auktoriserad grafik; ingen ny spekulativ C2-reparation.

## FREIGHT R2 och nästa grind
Fristående prober: 23 ROM,22 behållna,4390/4390 RGB-bilder,682/682 intervall,31056/31056 TIA-skrivningar; samtliga inklusive negativ713/713 intervall,32609 stores,4522/4565 bilder. Se R2 intake 7753627057. Vit PF och T2 replacement/fallback prioriteras; T3/T4 villkorade. Alla nio: tre fria, tre per lok. Detalj- och helvagnsflimmer tillåtet experimentellt; helst stabil kontrasterande pickupkropp, mät kategorier separat. Ingen ny slutpalett, ingen konstnärlig slutacceptans. FR1-W ($0E vit), FR1-H (T2) och villkorad FR1-R (T3/T4) enligt live order. Kräv färsk SMOKE_PASS, exakt C2 rebuild, verklig game-regression, skyddad grafik, faktisk 60fps gameplay med TIA-ljud. Ingen automatisk ny fas; MAIN och användare väljer kvalificerad kandidat, därefter separat VERIFICATION. Inga ändringar av frysta ROM eller main.

## Historisk HEALTH-intake (bevarad evidens, inte aktuellt mandat)
https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7751884739; https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752039259. MAIN har laddat ned faktiska tre delar, återställt full 124503460 B ZIP ac65072cd42c1ed6550a80eff18966862f135ed41ace906df3e6fb266ae65942, CRC och 1231/1231 manifest, C2/O3 ROM och bankdiff 79/0/0/0, åtta analysprogram med identiska resultat (sju JSON-objekt, en byteidentisk logg), faktisk MP4 hash och metadata. Ej ny nativekörning eller oberoende VERIFICATION.

WT-TIMING-001: två fysiska B3C-förlängningar335/443 linjer, sju rapporterade rasteravvikelser och en timerflagga är inte sju separata fysiska fel. O3 sparar399/370c i vittnen. C2 76/76 riktade fysiska vittnesintervall,3603/3603 kompletta aktiva intervall,3600/3600 konsument/Contact,3 terminala unmatched;10800/10800 matchade checkpoints,47 Flags-avvikelser med matchad konsument. #44/#37 min nominal192/200/185c vid provad maxlast,57c postguard i svårt vittne. Ingen global WCET.

WT-TIMING-002: B3C284/O3282/C2262 linjer kall startövergång. Start-only #32 schemaläggning, #44/#37 och warm #250 oförändrade. Speculativ InitMatch före FIRE; TouchCount/Seed/X och nio ändrade ready-RAM snapshots särskilt verifieringskrav. 510/510 seed/mode injicerade fulla RAM/SP,512/512 FIRE polls,299/299 cold kompletta intervall,290/290 efterföljande active/warm RAM,800/800 boundary/panelprov. C1 kort261-linjers negativ kontroll. Ingen extra startbild eller fördröjning i prov.

Resurser: C2 1259 oallokerade ROM-byte 81/492/130/556, största hål12/117/36/128, netto56 mer än O3, B3C1741. Ingen ny permanent RAM. Villkorad stack max6 av10, faktisk min01FA. O3/C2 lokal udda synlig kernel2–5c återvunnen vs B3C; inte garanterad ny grafikkapacitet. WT-OVERLAY-001 dispatch-only42/42 +50 extra, AB42 isolerar gemensam kontrollväg, inte reparerad eller promoverad overlay.

G3: 1200/1200 hela #44->#37 råsignaler,816000/816000 PF/GRP,628800/628800 råa ljudkanalspar C2 vs O3;16 riktade eventfixturer426/426 matchade,16 unmatched terminala. C2 kall naturlig stress29997/29997 kompletta,26776 active/active,2988 frozen/frozen,233 övriga,3571 inputs,53 poäng- och22 livsförändringar. Inget ytterligare konkret fel påvisat i prov. Ingen miljon, fullständig prescaler/high-load matris, ovillkorlig RAM/stack/deadline proof, full oberoende RGB/mixad PCM. 184s video autentisk men exakt A/V-sync ej bevisad. All residual kvarstår som verifieringsfrågor, ej produkt-PASS.

