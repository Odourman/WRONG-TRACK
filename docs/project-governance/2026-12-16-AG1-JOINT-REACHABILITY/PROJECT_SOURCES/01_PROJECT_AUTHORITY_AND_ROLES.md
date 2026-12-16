# 01 | WRONG TRACK! – projektauktoritet och roller
Version 2026-12-16 / MAIN V / AG1 JOINT REACHABILITY AUDIT I. Bindande live-order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7764420757. Föregående styrpaket c2b35ce9e5b89cf6500414c7674ac639863d649b bevaras historiskt.

## Aktuell auktoritet och stoppgrind
REPAIR_NEGATIVE_ACCEPTED / CORE_TIMING_PASS_BOUNDED / NEAR_GATE_TIMING_FAIL_CONDITIONAL / R4_INCOMPLETE / REACHABILITY_AUDIT_AUTHORIZED / NO_PROMOTION. MAIN V är samordnare. R1–R3 avslutade, R4 avbruten enligt bindande stopp; tidigare implementationsmandat STÄNGT. Enda aktiva mandat: ROM DEVELOPMENT – AG1 JOINT REACHABILITY AUDIT I, diagnostik utan produktändring, J1–J4 enligt live-order. RABC fryst negativt experiment SHA256 045d60301a8b9408c368909ff2eac15139d16db0431e699aef58e915875ffdb5, leveranscommit 181a32202323e69a7ebc9f874f91309066e573f0. M exakt kontroll; C2/W/ABS/RA/RAB och samtliga andra frysta versioner orörda. G1 FAIL, G2/G3 HOLD. Ingen optimering av ContactBank eller annan produktkod, fjärde reparationshypotes, tredje renderer, fullbredd F8, ny godsändring, HEALTH-implementation, självständig VERIFICATION, merge/release/PAL/E10/LAB IX. Ingen ny mekanik- eller grafikkompromiss. Nästa gate MAIN-intake av nåbarhets- och ljuddiagnos; separat beslut om framtida reparation/arkitektur/design. Historiska delar nedan är INTE nya mandat; vid konflikt gäller live-order.

## Roller
ROM DEVELOPMENT utför enbart diagnostik J1–J4, ingen produktimplementation. MAIN beslutar disposition; användaren beslutar konstnärliga/väsentliga designkompromisser. Ingen rollväxling eller annan aktiv utvecklingsfas. Tidigare 7758623525 reparationsorder avslutad, nu endast historisk teknisk referens. Inga nya ROM-kandidater.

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
