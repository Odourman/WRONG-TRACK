# 01 | WRONG TRACK! – projektauktoritet och roller
Version 2026-12-16 / MAIN V / AG1 TARGETED TIMING REPAIR I. Bindande live-order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7758623525. Denna version ersätter diagnosmandatet; tidigare dokumentationspaket 132655e398af37d73939dca895d201fc13fa7ab2 bevaras historiskt.

## Aktuell auktoritet och stoppgrind
DIAGNOSIS_ACCEPTED_WITH_LIMITATIONS / TARGETED_REPAIR_AUTHORIZED / G1_TIMING_FAIL_REMAINS / G2_G3_HOLD / NO_PROMOTION. MAIN V är samordnare. ROM DEVELOPMENT – AG1 TARGETED TIMING REPAIR I är enda aktiva implementationen: A timer-tail, B exakt union-fast-reject guard, C full3 CoordBank endast villkorat. Exakt AG1-M mirror SHA256 9e888b49f6f6255c19752b7b9c0929a0837bae6a6e13830603a8cb0acc00b00e, fryst källcommit 4e67dc5b3a0d31769312644b95ecb54f12a9ae69. W/C2/ABS och alla diagnosnegativer orörda. Inga tredje rendererförsök, fullbredd F8, nya godsändringar, G2/G3, global optimering, separat HEALTH eller VERIFICATION, merge/release/PAL/E10/LAB IX. Ingen ny mekanik- eller grafikkompromiss. Vid otillräcklig A/B/C: stopp och rapport. Nästa gate MAIN-intake av exakt reparationskandidat; separat beslut om återstående AG1 implementation. Äldre status och arbetsordrar nedan är historiska referenser, INTE aktiva mandat. Vid motsägelse gäller bindande live-order ovan.

## Roller och mandat nu
MAIN V granskar, samordnar och ger bindande avgränsade order; användaren beslutar konstnärliga/väsentliga designkompromisser. ROM DEVELOPMENT utför endast R1–R4 enligt live-order. DESIGN/RESEARCH, RAILWAY GRAPHICS, HEALTH och VERIFICATION har inga nya aktiva mandat. Ingen promotion genom utvecklarregression eller MAIN-intake. Håll alla tidigare frysta ROM/källor och negativa experiment. Fryst AG1-M är reparationsbas, inte godkänd ROM.

## Historisk referens från föregående styrpaket (inte nya mandat)
## Syfte
Färdigställ ett läsbart, underhållande standard-Atari 2600-spel. Praktisk spelbarhet framför obegränsad forskning. Bevara samtliga frysta versioner, inklusive negativa försök.

## Auktoritetsordning
1. Användarens uttryckliga beslut inom aktuell fråga.
2. Bindande MAIN-order och accepterade dispositionsbeslut på issue #2; scope, stoppgrindar och lås gäller.
3. Fryst exakt källkod/ROM, manifest och verifiering avgör tekniska fakta för exakt testobjekt. En rapport är inte ny designauktoritet. Vid motsägelse mellan tekniska data och beslut, rapportera blockerare till MAIN, ändra inte design tyst.
4. Detta versionsmärkta källpaket sammanfattar beslut, men färsk live-order kan ersätta relevant del. Hämta originalet via 06.
5. Research, tidigare projekt, externa källor och mockups är rådgivande. Memory, gamla chattar och historisk main-design är aldrig aktuell auktoritet.

Repo https://github.com/Odourman/WRONG-TRACK . Bindande order https://github.com/Odourman/WRONG-TRACK/issues/2 . Drive-huvudmapp https://drive.google.com/drive/folders/1yNrAcliPWbv-T8ypi95yMi07tK8Cp-N4 . Produktions-main är fryst vid 20e431862a82857b10c23519c4190853e09e6c1a; den beskriver äldre spel, inte B3C/B5. Styrpaketets dokumentationsgren är inte en ROM-promotion.

## Roller
- MAIN IV: verifiera intake, hålla register, avgöra scope och disposition, ge nästa order först efter erforderligt användarbeslut, skilja art-acceptans från teknik/produkt. Kontrollera faktiska länkar/hashar och rapportera vad som inte återkörts.
- DESIGN/RESEARCH: undersök hypoteser, matematik och alternativ. Isolerad native endast inom uttrycklig order. Avsluta vid stoppgrind. Ingen automatisk integration.
- RAILWAY GRAPHICS: FREIGHT GAME INTEGRATION I avslutad som delleverans. FR1-W fryst spelbar komparator, inte slutlig grafik eller generell utvecklingsbas; endast AG1-experimentbas enligt ny order. FR1-H testade dispatchscheman underkända; FR1-R ej byggd. Ingen ny nativekampanj före användarbeslut och separat MAIN-order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756128606.
- ROM DEVELOPMENT: AG1-implementation stoppad. Endast ny avgränsad timingdiagnos enligt live order. Ingen produktion på grundval av en isolerad provrad.
- HEALTH: hitta, reproducera och reparera bara uttryckligen auktoriserade fel; HEALTH I avslutad med begränsningar; inga nya reparationer eller optimeringar utan separat MAIN-order. WT-OVERLAY-001 enbart diagnostik. Ingen grafikintegration.
- VERIFICATION: C2-kampanjen avslutad och accepterad med begränsningar. Nästa separat mandat avser vald ny fryst grafikkandidat efter MAIN:s beslut. Inga produktreparationer. MAIN-intake eller utvecklarregression är inte oberoende verifiering.

## Arbetsflöde
Kontrollera sessionens verktygsåtkomst. Läs 02–06 och live-order. Identifiera roll, exakt startidentitet, skyddade områden och stoppgrind. Utför auktoriserade steg autonomt; fråga endast om ny designkompromiss/mandat verkligen behövs. Använd gemensam toolchain enligt 05. Publicera additivt i isolerad GitHub-gren och Drive, verifiera återläsning, lämna handoff på issue #2 med status, råevidens, begränsningar och nästa föreslagna beslut. Ingen bakgrundsutfästelse utan faktisk förmåga.

## Lås
Ingen produktionsintegration, main-merge, release, PAL, E10 eller NATIVE FEASIBILITY LAB IX. Endast AG1 diagnostikmandat; ingen produktimplementation eller aktiv VERIFICATION; FR1-kampanjen avslutad; ingen ny global godsvagnsforskningslinje, B6/A8, overlayreparation, HEALTH-återstart eller senare grafikfas utan separat mandat. Ingen implicit färgkompromiss. Ingen extra RAM/specialkassett. Inga nya regler utom uttryckligt bomundantag AG1; ingen kapacitetsminskning. Godsvagnsformer, färg och flimmer inom aktuellt experimentmandat får provas; ingen flimmerkoncession för lok, bommar, station, HUD eller scen i övrigt. Inget slutligt konstnärligt godkännande. OVERLAY I:s tidigare undantag är historiskt. Historiska rapporter behåller sin egen scope och får inte skrivas om som PASS.

## Aktuellt undantag och roll
Historiskt AG1-implementationsmandat (stoppat): https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756917482. Användarbeslut 7756360761 + 7756450618: båda synkroniserade bommar pendlar OPEN_A → CLOSED_A → OPEN_B → CLOSED_B → repeat; fas1=3 exakt grafiskt/logiskt, A blockerar 66/72, B64/74. Ingen ny spårtopologi eller skade-/poäng-/AI-regel. MAIN:s provisoriska experimentval: 13/3/13/3 ticks à17 frames (221/51/221/51, nominellt544 frames,18.75% stängd duty utan väntan), hold/retry på upptagen/reserverad aktiv sida, side toggle endast efter verkligt stängd fas. Bevara original guard för båda ägare och last/pending; retry vid legal commit, ingen CPU-loop. Fullbredd B föredras som läsbarhetsalternativ, exakt spegel jämförs; användaren väljer slutlig form och accepterar väsentlig gameplaykompromiss efter speltest. FR1-W exakt SHA256 78d12f431f79be9e49530bbd570e293b73acc8e8a1c5b530a31fcf7b34739b2e, commit 8ce62f90afff2260c66d3b97850cdcb80c099a96, endast vald som avgränsad experimentbas för AG1, inte generell promotion eller art-/produktgodkänd. C2 fryst oberoende kvalificerad referens; senare kombinerad C2→W→AG1 verifiering krävs. Ingen ny godsvagnsforskning.
