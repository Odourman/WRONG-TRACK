# 01 | WRONG TRACK! – projektauktoritet och roller
Version 2026-12-15 / C2 VERIFICATION AUTHORIZED. MAIN IV. Live order: https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752039259. Äldre styrpaket: https://github.com/Odourman/WRONG-TRACK/tree/e682c84b195c956b38f94bc436bbb40d5e2c5eb0/docs/project-governance/2026-12-15-HEALTH-AUTHORIZED.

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
- RAILWAY GRAPHICS: ingen aktiv grafikorder efter stängd B5 och OVERLAY I. Bevara låsta former och spel; nya experiment kräver separat order.
- ROM DEVELOPMENT: implementera endast separat uttryckligen auktoriserade kvalificerade funktioner. Ingen produktion på grundval av en isolerad provrad.
- HEALTH: hitta, reproducera och reparera bara uttryckligen auktoriserade fel; HEALTH I avslutad med begränsningar; inga nya reparationer eller optimeringar utan separat MAIN-order. WT-OVERLAY-001 enbart diagnostik. Ingen grafikintegration.
- VERIFICATION: enda aktiva arbetsmandat, oberoende teknisk kvalificering av exakt C2 enligt https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7752039259. Inga produktreparationer. MAIN-intake eller utvecklarregression är inte oberoende verifiering.

## Arbetsflöde
Kontrollera sessionens verktygsåtkomst. Läs 02–06 och live-order. Identifiera roll, exakt startidentitet, skyddade områden och stoppgrind. Utför auktoriserade steg autonomt; fråga endast om ny designkompromiss/mandat verkligen behövs. Använd gemensam toolchain enligt 05. Publicera additivt i isolerad GitHub-gren och Drive, verifiera återläsning, lämna handoff på issue #2 med status, råevidens, begränsningar och nästa föreslagna beslut. Ingen bakgrundsutfästelse utan faktisk förmåga.

## Lås
Ingen produktionsintegration, main-merge, release, PAL, E10 eller NATIVE FEASIBILITY LAB IX. Ingen ny godsvagnsforskningslinje, B6/A8, overlayreparation, HEALTH-återstart eller grafikfas utan separat mandat. Ingen implicit färgkompromiss. Ingen extra RAM/specialkassett. Inga nya former, regler, kapacitetsminskning eller flimmer utan uttryckligt mandat. OVERLAY I:s tillfälliga detaljflimmerundantag har upphört. Historiska rapporter behåller sin egen scope och får inte skrivas om som PASS.
