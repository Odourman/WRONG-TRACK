# Individuell lösningsmatris, 48 problem

? = ej uppmätt eller budgeterat; 0 mål = designmål, inte mätresultat. Kostnader är inte additiva. Research, inte produktgodkännande.

## G01 — Hela rälsrader färgsätts trots att signalen endast avser en specifik plats.

- **Klassificering:** Delvis lösbar
- **Evidens:** G1T använder COLUPF gemensamt; SRow 72 cykler före WSYNC
- **Grundorsak:** Färgregister per PF, inte per nod
- **Alternativ:** Lokal PF-symbol; ball med gemensam färg; tidsstyrt COLUPF
- **Rekommendation:** Prova statisk PF-symbol plus redundant signal före färgkernel
- **Matematisk/teknisk motivering:** 76 cykler/linje; extra STA kostar 3 cykler + dataladdning
- **Förväntad förbättring:** Mer lokal läsbarhet utan ny färgskrivning
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?; synlig kernel oförändrad först
- **Beroenden:** T01, U03
- **Risk:** Hög för färgkernel, medel symbol
- **Övrig påverkan:** G04 U03 U04
- **Praktiskt resultat:** Ingen ny symbol-ROM
- **Acceptansmetod:** Pixeloracle och lästest; 262 rasterlinjer alla grenar

## G02 — Andra och tredje godsvagnen har förenklade silhuetter.

- **Klassificering:** Delvis lösbar
- **Evidens:** G1T fallback M0/M1 och P1; exakta gamla pixelkontroller
- **Grundorsak:** Missiles har bredd men inte 8-bitars GRP-mask
- **Alternativ:** NUSIZ; vertikal multiplex; adaptiv fallback
- **Rekommendation:** Behåll nuvarande fallback vid överlapp; prova P1-återanvändning i skilda Y-band
- **Matematisk/teknisk motivering:** Intervallgraf: högst två godtyckliga player-masker samtidigt utan tidsmultiplex
- **Förväntad förbättring:** Tydligare vagn när resurser finns
- **ROM:** ?
- **RAM:** ?
- **CPU:** ? per band
- **Beroenden:** T04 T05 T01
- **Risk:** Hög
- **Övrig påverkan:** G07 G03
- **Praktiskt resultat:** G2/H ändrar ej grafiken
- **Acceptansmetod:** Naturliga 0–3 vagnar, pixelmask, inga försvinnanden

## G03 — Rälsen och kurvorna är kantiga.

- **Klassificering:** Acceptabel hårdvarubegränsning
- **Evidens:** PF0/1/2, sex skrivningar per SRow
- **Grundorsak:** 40 PF-kolumner, varje bit fyra color clocks
- **Alternativ:** Spriteoverlay; högre vertikal detalj; ändrade PF-masker
- **Rekommendation:** Förfina kurvornas steg men behåll tydlig järnväg
- **Matematisk/teknisk motivering:** Rasterkvantisering 160/40=4 clocks/bit
- **Förväntad förbättring:** Bättre silhuett, ej äkta sub-PF-upplösning
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?; fasta skrivtider
- **Beroenden:** T01 T03
- **Risk:** Medel
- **Övrig påverkan:** G01 G04 G10
- **Praktiskt resultat:** Ej ny grafiktest
- **Acceptansmetod:** Referensbilder, pixeloracle, fysisk TV

## G04 — Växlarna skulle kunna vara tydligare.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Tre alternativnoder per karta
- **Grundorsak:** Smal PF-silhuett och färgberoende
- **Alternativ:** Notch; pil; lokal ball
- **Rekommendation:** Formkoda växlar i PF-tabeller före dynamiska overlays
- **Matematisk/teknisk motivering:** 6 alternativnoder kan kodas med 1-bitstillstånd per nod
- **Förväntad förbättring:** Snabbare vägval
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?; sikta på oförändrad kernel
- **Beroenden:** G01 U04
- **Risk:** Medel
- **Övrig påverkan:** U03 U04
- **Praktiskt resultat:** 384 maskinkodstester verifierar grafen, ej symboler
- **Acceptansmetod:** Oberoende spelare identifierar rätt växel och riktning

## G05 — Stationerna är inte tillräckligt självförklarande.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Leveransnoder $5D/$8E
- **Grundorsak:** Form och plats är inte instruktion
- **Alternativ:** Stationsikon; titellegend; blink vid last
- **Rekommendation:** Två distinkta statiska symboler plus kort legend
- **Matematisk/teknisk motivering:** Två klasser kräver minst 1 bit redundant semantik
- **Förväntad förbättring:** Skilj leverans från gods
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?; tabellbyte prioriteras
- **Beroenden:** U01 U02
- **Risk:** Låg–medel
- **Övrig påverkan:** G06 U02
- **Praktiskt resultat:** Ingen symbol-ROM
- **Acceptansmetod:** Nybörjare identifierar station före första leverans

## G06 — Godsmarkeringarna är abstrakta.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Pickup-noder $56/$89/$8B
- **Grundorsak:** Abstrakt PF-form
- **Alternativ:** PF-låda; fast liten ikon; blink
- **Rekommendation:** Statisk lådsilhuett och eventfeedback
- **Matematisk/teknisk motivering:** 3 positioner, maxlast 3; ikonen behöver inte eget objekt
- **Förväntad förbättring:** Tydligare pickup
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?; tabellbyte
- **Beroenden:** G05 T03
- **Risk:** Låg–medel
- **Övrig påverkan:** U06 B08
- **Praktiskt resultat:** Ej testad
- **Acceptansmetod:** Pixeloracle plus identifieringstest

## G07 — Lokets grafik vid vertikal rörelse är förenklad.

- **Klassificering:** Delvis lösbar
- **Evidens:** G1T har särskild vertikal lokmask; G1T CI positioner PASS
- **Grundorsak:** P0-bredd och form varierar med riktning
- **Alternativ:** Vertikal mask; anpassad lokprofil
- **Rekommendation:** Ny vertikal mask inom befintliga bildrader
- **Matematisk/teknisk motivering:** Minimera maskavstånd mot sidolok med läsbarhetskrav
- **Förväntad förbättring:** Ökad igenkänning
- **ROM:** ?; helst ersättning
- **RAM:** 0 mål
- **CPU:** 0 mål om bara data
- **Beroenden:** G02 T04
- **Risk:** Medel
- **Övrig påverkan:** G02
- **Praktiskt resultat:** Ej ny mask
- **Acceptansmetod:** Maskoracle och blind jämförelse vid vertikal körning

## G08 — Explosionens sista fas liknar violett energi snarare än rök.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** CrashColor sista fem bildrutor $6C
- **Grundorsak:** Violett färg associeras med energi
- **Alternativ:** Neutral grå; mörkgrå; glesare mask
- **Rekommendation:** A/B-test neutral grå och avtagande mask
- **Matematisk/teknisk motivering:** En konstantändring kan bevara tidsprofil
- **Förväntad förbättring:** Tydligare röklik avklingning
- **ROM:** 0 vid konstantbyte
- **RAM:** 0
- **CPU:** 0 vid konstantbyte
- **Beroenden:** G09 V07
- **Risk:** Låg
- **Övrig påverkan:** U07
- **Praktiskt resultat:** Arkiverad G1T har 408 explosionsrutor; ny färg ej byggd
- **Acceptansmetod:** Palett- och TV-test, samtliga 24 faser

## G09 — Vissa färger kan vara svåra att skilja åt vid nedsatt färgseende.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** G1T förbättrade kontrast; faktisk AV tillgänglig
- **Grundorsak:** Färgseende och olika TIA-paletter
- **Alternativ:** Formkodning; luminans; färgmatris
- **Rekommendation:** Redundant form före ny färgpalett
- **Matematisk/teknisk motivering:** Minst två diskriminerbara attribut per kritisk signal
- **Förväntad förbättring:** Tillgänglighet
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ? 
- **Beroenden:** U03 V07
- **Risk:** Medel
- **Övrig påverkan:** G01 G08 U04
- **Praktiskt resultat:** Ingen färgseendetest
- **Acceptansmetod:** Simulerade paletter + mänsklig test; ej enbart RGB

## G10 — Begränsad visuell miljövariation.

- **Klassificering:** Kräver separat implementation
- **Evidens:** Två unika kartgrafer; bank 0/1
- **Grundorsak:** ROM och PF-data
- **Alternativ:** Temavarianter; topologier; parametriska masker
- **Rekommendation:** Komprimera logisk graf först; tema via tabellbyten
- **Matematisk/teknisk motivering:** G2 frigör 241 B/bank netto; ytterligare graf kräver även PF-data
- **Förväntad förbättring:** Variation utan bankökning
- **ROM:** ? inom frigjord yta
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** G2 B03 T01
- **Risk:** Medel–hög
- **Övrig påverkan:** B08 B09
- **Praktiskt resultat:** G2 grafkod praktiskt bevisad
- **Acceptansmetod:** Separat kartoracle, unika kartor, bank- och pixelkontroll

## B01 — En försiktig strategi kan nå nivå 9 utan kollisioner.

- **Klassificering:** Delvis lösbar
- **Evidens:** F2/G1T försiktig nivå 9; modell och tidigare Q2
- **Grundorsak:** 3 leveranser oavsett last
- **Alternativ:** Q2; Q3; bibehåll riskfri väg
- **Rekommendation:** Premiera större last och behåll möjligheten till säkert spel
- **Matematisk/teknisk motivering:** Kvoter styr tid till nivå, inte tvång till kollision
- **Förväntad förbättring:** Mindre trivial progression
- **ROM:** ?
- **RAM:** 0 mål (Delivered)
- **CPU:** ? vid leverans
- **Beroenden:** B05 U05
- **Risk:** Medel
- **Övrig påverkan:** B04 B07
- **Praktiskt resultat:** Q2 separat byggd; Q3 modell och isolerad maskinkodsrutin
- **Acceptansmetod:** Jämför försiktig/expert och mänskliga grupper

## B02 — Spelet blir förutsägbart när spelaren lär sig bommönstren.

- **Klassificering:** Kräver separat implementation
- **Evidens:** GateLimits deterministisk 128-tickscykel
- **Grundorsak:** Periodiska förutsägbara faser
- **Alternativ:** Fasförskjutning; tabellsekvens; PRNG
- **Rekommendation:** Pröva förutsägbar men varierad fas per karta/leverans
- **Matematisk/teknisk motivering:** Förskjutning modulo 128 måste behålla beslutstid
- **Förväntad förbättring:** Variation utan osynliga faror
- **ROM:** ?
- **RAM:** ? 0–1 målsättning
- **CPU:** ?
- **Beroenden:** U03 B07
- **Risk:** Hög
- **Övrig påverkan:** B08 T06
- **Praktiskt resultat:** Modell har nuvarande determinism
- **Acceptansmetod:** Riskoracle för alla 128 faser, mänsklig rättvisetest

## B03 — Endast två unika spårtopologier.

- **Klassificering:** Kräver separat implementation
- **Evidens:** Båda 192-nodgrafer; 66 giltiga vardera
- **Grundorsak:** F6 två gameplay-banker
- **Alternativ:** Nya banker otillåtna; parametrisk graf; alternativa kartdata
- **Rekommendation:** G2 som första resursåtervinning, först därefter ny graf
- **Matematisk/teknisk motivering:** 6 tokenvärden, 4 bitar; sparar 288 B data/bank
- **Förväntad förbättring:** Utrymme för topologi
- **ROM:** G2 −241 B/bank netto
- **RAM:** 0
- **CPU:** extra nodavkodning
- **Beroenden:** G10 B08
- **Risk:** Medel–hög
- **Övrig påverkan:** B02 B09
- **Praktiskt resultat:** 384 nodfall, 7572 rutor/ROM PASS avgränsat
- **Acceptansmetod:** Ny karta kräver även PF, risk, ruttoracle

## B04 — Begränsad ytterligare utmaning efter nivå 9.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** LevelCap 9; GateLimit 76 på nivå 9
- **Grundorsak:** Statisk slutnivå
- **Alternativ:** Prestige; sekvens efter nivå 9; ny kartvariation
- **Rekommendation:** Behåll 9 i HUD tills endgame design kvalificeras
- **Matematisk/teknisk motivering:** Avtagande marginalnytta av gate-reduktion; risk för omöjlighet
- **Förväntad förbättring:** Meningsfull endgame
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** B03 B06
- **Risk:** Hög
- **Övrig påverkan:** B10 U05
- **Praktiskt resultat:** Modell utvärderar tid och poäng, ej människa
- **Acceptansmetod:** Långtidstest, riskvägar får inte bli omöjliga

## B05 — Nivåprogressionen premierar inte större laster i G1T.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad i G1T
- **Evidens:** F2 tre leveranser; Q2 5–10 kreditkvot efter nivå 2
- **Grundorsak:** Laststorlek påverkar endast poäng
- **Alternativ:** Q2 riskbonus; Q3 endast last
- **Rekommendation:** Q3 som jämförelse till Q2, inte integration
- **Matematisk/teknisk motivering:** Summa krediter >= kvot, 1–3 last eller +1 risk
- **Förväntad förbättring:** Belöna effektiv last
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ? vid leverans
- **Beroenden:** B01 U05
- **Risk:** Medel
- **Övrig påverkan:** B07 B04
- **Praktiskt resultat:** Q2 CI tidigare PASS separat; Q3 258 maskinkodsfall PASS, ingen full gameplay
- **Acceptansmetod:** G1T-baserad isolerad kandidat, faktisk controllerkampanj

## B06 — Skickliga spelare kan nå poängtaket relativt snabbt.

- **Klassificering:** Kräver separat implementation
- **Evidens:** BCD fyra siffror, saturation 9999
- **Grundorsak:** Ändlig poängdomän
- **Alternativ:** Prestige; score rollover + tydlig flagga; behåll cap
- **Rekommendation:** Först mät verklig kapptid; ändra inte BCD i onödan
- **Matematisk/teknisk motivering:** 4 BCD-siffror 10^4 tillstånd
- **Förväntad förbättring:** Motverka motivationsstopp
- **ROM:** ?
- **RAM:** ? om extra siffra
- **CPU:** ?
- **Beroenden:** B04 U05 L04
- **Risk:** Hög
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Modell mäter cap; ej ny ROM
- **Acceptansmetod:** Poängoracle kring 9999, high score och reset

## B07 — Risk- och belöningsförhållandet är inte mänskligt kvalificerat.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** Tidigare F2/Q2 och ny simulerad policyjämförelse
- **Grundorsak:** Modellpreferenser är inte mänskliga
- **Alternativ:** Kontrollerad A/B; risk/poäng- och tidsmått
- **Rekommendation:** Testa F2, Q2, Q3 utan påtvingad risk
- **Matematisk/teknisk motivering:** Pareto: säkerhet, tid till nivå, poäng, riskval
- **Förväntad förbättring:** Balanserad utmaning
- **ROM:** 0 för test
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** B01 B05 V04 V05
- **Risk:** Hög osäkerhet
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Modell kalibrerad, ej human
- **Acceptansmetod:** Blind test med nybörjare/expert och förhandsdefinierade mått

## B08 — Begränsad variation i godsplaceringen.

- **Klassificering:** Kräver separat implementation
- **Evidens:** Tre fasta pickupnoder
- **Grundorsak:** PickupEvent hårdkodad
- **Alternativ:** Tabellstyrda noder; rotation av pickup
- **Rekommendation:** Tabellstyrning endast om kartdata och vägoracle håller
- **Matematisk/teknisk motivering:** Giltiga noder 66; uteslut faronoder och omöjliga leveranser
- **Förväntad förbättring:** Variation
- **ROM:** ?
- **RAM:** ?
- **CPU:** ? per nod
- **Beroenden:** G2 B03
- **Risk:** Medel–hög
- **Övrig påverkan:** G06 B09
- **Praktiskt resultat:** Ej testad
- **Acceptansmetod:** Reachability och alla leveranskombinationer

## B09 — Avsaknad av alternativa hinder och bonusföremål.

- **Klassificering:** Kräver separat implementation
- **Evidens:** Nuvarande fasta risk- och faronoder
- **Grundorsak:** Inget extra föremåls-/hindersystem
- **Alternativ:** Bonusnod; tidsbegränsad last; alternativ hinder
- **Rekommendation:** Prioritera kartor före nya objekttyper
- **Matematisk/teknisk motivering:** Extra state och grafkantvillkor ökar kombinatoriskt
- **Förväntad förbättring:** Potentiellt mer variation
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** B03 T04
- **Risk:** Hög
- **Övrig påverkan:** B08 U07
- **Praktiskt resultat:** Ej testad
- **Acceptansmetod:** Separat designbeslut, pixel-, score-, collisionoracle

## B10 — Långsiktig spelglädje och omspelningsvärde är inte bevisade.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** Ingen modell bevisar spelglädje
- **Grundorsak:** Subjektiv upplevelse
- **Alternativ:** Upprepad spelsession, intervjuer, telemetry
- **Rekommendation:** Blind jämförbar testserie med frivilliga
- **Matematisk/teknisk motivering:** Retentionsmått och preferensintervall, ej artificiell agentproxy
- **Förväntad förbättring:** Kvalificerat omspelningsvärde
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** V04 V05 B07
- **Risk:** Medel
- **Övrig påverkan:** Alla B
- **Praktiskt resultat:** Ej genomfört
- **Acceptansmetod:** Faktiska mänskliga sessioner och återspel

## U01 — Titelskärmen förklarar inte hela risk- och belöningsmekaniken.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** G1T titelskärm med kontroller, inte full risklegend
- **Grundorsak:** Begränsad skärmplats
- **Alternativ:** Två sidor; kort legend; demo
- **Rekommendation:** Kort 2-raders risk/leveranslegend, separat tutorial om plats
- **Matematisk/teknisk motivering:** Information per tecken/visningstid
- **Förväntad förbättring:** Snabbare förståelse
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** U08 U02
- **Risk:** Medel
- **Övrig påverkan:** G05 U03
- **Praktiskt resultat:** Ej ny titel
- **Acceptansmetod:** Nybörjare återberättar regler efter kort visning

## U02 — Skillnaden mellan säker leverans och riskleverans är inte självklar för en ny spelare.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Säker $5D, risk $8E; poäng 10/40/90 och 20/60/120
- **Grundorsak:** Skillnad saknar tydlig formlegend
- **Alternativ:** Stationsform; leveransflash; titellegend
- **Rekommendation:** Unika stationsformer + explicit risktext
- **Matematisk/teknisk motivering:** Belöningstillväxt av last och risktillägg måste förklaras
- **Förväntad förbättring:** Förståelse för riskval
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?
- **Beroenden:** G05 U01
- **Risk:** Medel
- **Övrig påverkan:** B07
- **Praktiskt resultat:** Modell jämför regelverket, ej läsbarhet
- **Acceptansmetod:** Nybörjare väljer medvetet säker/risk

## U03 — Signalernas betydelse bygger till stor del på färg.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Färgregister indikerar varning/risk
- **Grundorsak:** Färg ensam bär semantik
- **Alternativ:** Notch; pil; blink med begränsad frekvens
- **Rekommendation:** Formkodning utan global färgbyte
- **Matematisk/teknisk motivering:** Två oberoende visuella attribut per läge
- **Förväntad förbättring:** Bättre diskrimination
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** G01 G09
- **Risk:** Medel
- **Övrig påverkan:** U04
- **Praktiskt resultat:** Ej ny symbol
- **Acceptansmetod:** Gråskala, färgseende, faktisk konsol

## U04 — Det är inte tillräckligt tydligt vilken väg som är vald.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Armed och valda Next/Alt observerade
- **Grundorsak:** Val indikeras indirekt
- **Alternativ:** Växelindikator; pil; HUD-status
- **Rekommendation:** Visa vald väg med form vid växel
- **Matematisk/teknisk motivering:** Armed är en binär variabel; visuellt 1 bit
- **Förväntad förbättring:** Mindre felval
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?
- **Beroenden:** G04 U03 T01
- **Risk:** Medel
- **Övrig påverkan:** B07
- **Praktiskt resultat:** G2 grafavkodning PASS, indikator ej
- **Acceptansmetod:** Båda riktningar, tidigt/sent val, oracle

## U05 — Det saknas tydlig information om hur nära spelaren är nästa nivå.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Delivered visas inte; LevelGlyph finns
- **Grundorsak:** HUD saknar framsteg
- **Alternativ:** Kvotstreck; siffra; återanvänd nivåfält
- **Rekommendation:** Kvotindikator samtidigt med vald progression
- **Matematisk/teknisk motivering:** Q2 högst 10 krediter, 4 bitar räcker
- **Förväntad förbättring:** Förstå nivåkrav
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?
- **Beroenden:** B05 G2H
- **Risk:** Medel
- **Övrig påverkan:** U06 B04
- **Praktiskt resultat:** G2H eventstyrd HUD testad, indikator ej
- **Acceptansmetod:** HUD-oracle vid alla kvoter och reset

## U06 — Liv- och lastindikatorerna saknar självförklarande symboler.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** HudLives och HudCargoRows masktabeller
- **Grundorsak:** Mönster ej självförklarande
- **Alternativ:** Lok/låda-ikoner; legend
- **Rekommendation:** Byt masktabeller utan ändrade värden
- **Matematisk/teknisk motivering:** Fyra möjliga värden per räknare
- **Förväntad förbättring:** Snabbare läsning
- **ROM:** ? helst ersättning
- **RAM:** 0
- **CPU:** 0 mål
- **Beroenden:** G06 U05
- **Risk:** Låg–medel
- **Övrig påverkan:** U01
- **Praktiskt resultat:** 69-byte jämförelse visar oförändrad HUD
- **Acceptansmetod:** Pixeloracle och nytillkomna spelares tolkning

## U07 — Begränsad information om varför en kollision inträffade.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** CrashKind = vagnindex+1; CrashX/Y bevaras
- **Grundorsak:** Orsak (bom/ytterkant) saknar separat symbol
- **Alternativ:** Kort orsakskod; särskilt ljud; markerad plats
- **Rekommendation:** Utnyttja kollisionens nod i CaptureCrash
- **Matematisk/teknisk motivering:** Två orsaker kräver 1 bit; vagnindex redan lagrat
- **Förväntad förbättring:** Förklarad kollision
- **ROM:** ?
- **RAM:** ? 0–1
- **CPU:** ?
- **Beroenden:** G08 L03
- **Risk:** Medel
- **Övrig påverkan:** B07 V03
- **Praktiskt resultat:** Crash-origin oracle tidigare PASS
- **Acceptansmetod:** Alla naturliga/fixture-kollisioner, korrekt orsak

## U08 — G1T:s nya titelskärm är relativt texttät.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** G1T titelgrafik finns i bank3
- **Grundorsak:** Textmängd och begränsad PF-font
- **Alternativ:** Kortare rubrik; andra sida; demo
- **Rekommendation:** Blind test av kompakt legend före ändring
- **Matematisk/teknisk motivering:** Läsningstid/korrekt återgivning, ej bara teckenräkning
- **Förväntad förbättring:** Snabbare start
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** U01
- **Risk:** Medel
- **Övrig påverkan:** V04
- **Praktiskt resultat:** Ej mänskligt test
- **Acceptansmetod:** Jämför G1T med ny textvariant

## L01 — Motorljudet kan upplevas som monotont.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** G1T faktisk TIA-ljudström; PSD lågfrekvent struktur
- **Grundorsak:** Periodiskt motorljud
- **Alternativ:** Varierad pulsfrekvens; nivåprofil
- **Rekommendation:** Behåll grundrytm; testa små variationer med samma SFX-prioritet
- **Matematisk/teknisk motivering:** Periodiskt spektrum kan mätas, upplevelse kräver lyssnare
- **Förväntad förbättring:** Mindre monotoni
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** L02 L06
- **Risk:** Medel
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Numerisk G1T ljudanalys genomförd
- **Acceptansmetod:** Lång blind A/B-lyssning, inga störande toppar

## L02 — Ljudets subjektiva kvalitet är inte fullständigt bedömd.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** 8 125 705 råa G1T-ljudsamples; faktisk MP4
- **Grundorsak:** Subjektivt ljud
- **Alternativ:** Blind A/B; faktisk konsol
- **Rekommendation:** Bedöm ljud på flera högtalare och sessioner
- **Matematisk/teknisk motivering:** RMS/PSD/clipping är inte preferensmått
- **Förväntad förbättring:** Kvalificerad ljudbild
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** L01 L06 V06
- **Risk:** Låg teknisk
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Numerisk audit, ej subjektiv bedömning
- **Acceptansmetod:** Mänsklig ljudpanel

## L03 — Begränsad musikalisk återkoppling vid nivåövergångar.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** Nivåövergång i Deliver/LevelCap; SFX-dispatch
- **Grundorsak:** Ingen särskild kvalificerad nivåfanfar
- **Alternativ:** Kort stigande tonsekvens; befintlig SFX
- **Rekommendation:** Prova kort nivåsignal i overscan, respektera crashprio
- **Matematisk/teknisk motivering:** TIA två kanaler; sekvens får ej blockera kernel
- **Förväntad förbättring:** Tydlig nivåfeedback
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** T01 L04 U05
- **Risk:** Medel
- **Övrig påverkan:** U07 B04
- **Praktiskt resultat:** Ej ny SFX-ROM
- **Acceptansmetod:** Registertrace, övergång med krasch och leverans

## L04 — Ingen särskilt kvalificerad NEW BEST-effekt.

- **Klassificering:** Lösning identifierad men ännu inte praktiskt kvalificerad
- **Evidens:** HighDone uppdaterar best BCD
- **Grundorsak:** Ingen särskild new-best cue
- **Alternativ:** Kort SFX när nytt rekord eller vid game over
- **Rekommendation:** Föredra slutlig rekordflagga framför varje poängökning
- **Matematisk/teknisk motivering:** Monoton best, skilj initialt 0 från nytt rekord
- **Förväntad förbättring:** Rekordfeedback utan ljudspam
- **ROM:** ?
- **RAM:** ? 0–1
- **CPU:** ?
- **Beroenden:** L03 B06
- **Risk:** Medel
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Ej ny effekt
- **Acceptansmetod:** Scoreoracle och audio-prioritetsmatris

## L05 — Enstaka överstyrda samplingar i tidigare AAC-videoexport.

- **Klassificering:** Inte längre aktuell för testad export
- **Evidens:** G1T CI MP4 decoded peak 0.807622, 0 samples abs>=1
- **Grundorsak:** Tidigare AAC-exportproblem, inte bevisad TIA-klippning
- **Alternativ:** Normalisering; limiter; behåll -1 dBFS marginal
- **Rekommendation:** Behåll fungerande export; verifiera varje leverans
- **Matematisk/teknisk motivering:** peak 20log10(0.8076)=-1.85 dBFS
- **Förväntad förbättring:** Undvik klippning i export
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** V02
- **Risk:** Låg
- **Övrig påverkan:** L02
- **Praktiskt resultat:** Ny numerisk audit av 15496 bildrutor + PCM
- **Acceptansmetod:** Full decode, peak/true-peak, synk

## L06 — Ljudvariationen under längre spelomgångar är otillräckligt utvärderad.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** G1T 15496 rutor med TIA; PSD beräknad
- **Grundorsak:** Begränsad långtidspreferens
- **Alternativ:** Lång uppspelning; spektral segmentanalys
- **Rekommendation:** Jämför motor, pickup, leverans, krasch i längre session
- **Matematisk/teknisk motivering:** Segmenterad effekt- och variationstatistik; inte mänsklig kvalitet
- **Förväntad förbättring:** Undvik ljudtrötthet
- **ROM:** 0 för test
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** L01 L02 V05
- **Risk:** Medel
- **Övrig påverkan:** B10
- **Praktiskt resultat:** Numerisk audit, ej långtidslyssning
- **Acceptansmetod:** Minst flera fulla sessioner och mänsklig bedömning

## T01 — Begränsad cykelmarginal i renderingskerneln.

- **Klassificering:** Delvis lösbar
- **Evidens:** SRow 72 cykler före WSYNC, G2H skippar HUD-arbete i overscan
- **Grundorsak:** TIA-skrivdeadlines; HUD-arbete upprepas
- **Alternativ:** G2H; omplanera register; adaptiv kernel
- **Rekommendation:** G2H för overscan; synlig kernel separat
- **Matematisk/teknisk motivering:** 76 cykler/linje, 75 inklusive WSYNC; ingen generell marginal
- **Förväntad förbättring:** Mer overscan-marginal, inte automatiskt synlig
- **ROM:** G2H −221 B/bank netto
- **RAM:** 0
- **CPU:** HudFast 25 cykler på skip-väg; full WCET ej mätt
- **Beroenden:** T02 G01
- **Risk:** Hög
- **Övrig påverkan:** G02 G04 G10
- **Praktiskt resultat:** 7572 parvisa rutor med 262 rasterlinjer
- **Acceptansmetod:** Worst-case och TIA-write trace per raster

## T02 — Begränsad stackmarginal, tidigare uppmätt till $F9.

- **Klassificering:** Delvis lösbar
- **Evidens:** G1T CI min SP F9; guard A5
- **Grundorsak:** Nästlade JSR, stack delar RIOT RAM
- **Alternativ:** Tailcall; eliminera onödiga anrop
- **Rekommendation:** Behåll F9 guard; analysera call graph innan byte återanvänds
- **Matematisk/teknisk motivering:** Varje JSR kostar 2 stackbyte; G2 decoder är nytt JSR
- **Förväntad förbättring:** Minskad risk för stack/RAM-kollision
- **ROM:** ?
- **RAM:** 0 mål
- **CPU:** ?
- **Beroenden:** T01
- **Risk:** Hög
- **Övrig påverkan:** Alla T
- **Praktiskt resultat:** G2 decoder 384 stackåterställningar, alla parvisa guards A5
- **Acceptansmetod:** Mät min SP och canary under worst-case inklusive reset

## T03 — Playfield-upplösningen begränsar rälsens detaljrikedom.

- **Klassificering:** Acceptabel hårdvarubegränsning
- **Evidens:** TIA PF: 20 bits/halva
- **Grundorsak:** 160 color clocks/40 celler
- **Alternativ:** Högre vertikal detalj; sprites; asym PF
- **Rekommendation:** Bevara PF för räls; använd symboler och lokala overlays selektivt
- **Matematisk/teknisk motivering:** 4 clocks/bit
- **Förväntad förbättring:** Skarpare semantik, ej högre fysisk PF-upplösning
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** T01 G03
- **Risk:** Hög vid overlay
- **Övrig påverkan:** G04 G05
- **Praktiskt resultat:** Ej ny renderkernel
- **Acceptansmetod:** Pixelfidelity och TIA deadlines

## T04 — TIA:s två players och två missiles begränsar individuella vagngrafiker.

- **Klassificering:** Acceptabel hårdvarubegränsning
- **Evidens:** TIA P0/P1/M0/M1; G1T fallback
- **Grundorsak:** Hårdvaruobjekt, missiles saknar bitmask
- **Alternativ:** NUSIZ; tidsmultiplex; vertikala zoner
- **Rekommendation:** Hybrid endast vid bevisad separerbarhet; fallback för samtidighet
- **Matematisk/teknisk motivering:** Intervallgraf och delad färg, max två självständiga GRP per samtidighet
- **Förväntad förbättring:** Bättre vagnar i möjliga lägen
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** T01 T05
- **Risk:** Hög
- **Övrig påverkan:** G02 G07
- **Praktiskt resultat:** Ingen ny kernel
- **Acceptansmetod:** Täta vagnlägen, collision och inga försvinnanden

## T05 — Begränsningar vid samtidig positionering och färgsättning av flera objekt.

- **Klassificering:** Delvis lösbar
- **Evidens:** COLUP0 delas med M0, COLUP1 med M1, positionstid
- **Grundorsak:** Objektregister delar färg och timing
- **Alternativ:** Fasvis omplacering; färgkompromiss
- **Rekommendation:** Behåll nuvarande fallback, pröva vertikala zoner
- **Matematisk/teknisk motivering:** Konfliktgraf för samtidiga objekt
- **Förväntad förbättring:** Färre resurskonflikter
- **ROM:** ?
- **RAM:** ?
- **CPU:** ?
- **Beroenden:** T01 T04
- **Risk:** Hög
- **Övrig påverkan:** G01 G02 G09
- **Praktiskt resultat:** Ej praktiskt kvalificerad
- **Acceptansmetod:** Alla worst-case överlapp och positioner

## T06 — Samtliga tänkbara kombinationer av input och rastertiming är inte uttömmande verifierade.

- **Klassificering:** Kräver oberoende verifiering
- **Evidens:** 24 154 logikövergångar kalibrerade, 22 716 nya rutor; ej uttömmande
- **Grundorsak:** Input- och rastertillstånd växer kombinatoriskt
- **Alternativ:** Gränsvärden; property-test; formell modell
- **Rekommendation:** Fas x gateclock x last x växel x state; fuzz med seed
- **Matematisk/teknisk motivering:** 8×128×4×2=8192 kombinationer redan innan historik
- **Förväntad förbättring:** Större täckning
- **ROM:** 0 produkt
- **RAM:** 0 produkt
- **CPU:** 0 produkt
- **Beroenden:** V01
- **Risk:** Hög
- **Övrig påverkan:** Alla T
- **Praktiskt resultat:** Modell och avgränsade Gopher-tester
- **Acceptansmetod:** Separat verifierare, gränsfall + replay

## V01 — Oberoende verifiering av G1T.

- **Klassificering:** Kräver oberoende verifiering
- **Evidens:** G1T utvecklings-CI success, ej oberoende
- **Grundorsak:** Rollseparation
- **Alternativ:** Oberoende checkout och rådataoracle
- **Rekommendation:** Separat VERIFICATION accepterar exakt SHA
- **Matematisk/teknisk motivering:** Identiska bytes och reproducerbar testmängd
- **Förväntad förbättring:** Teknisk kvalificering
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** T06 V02
- **Risk:** Medel
- **Övrig påverkan:** Alla
- **Praktiskt resultat:** Denna research är inte oberoende release-verifiering
- **Acceptansmetod:** Ny verifierare och dokumenterat mandat

## V02 — Fullständig representativ G1T-longplay med faktiskt TIA-ljud.

- **Klassificering:** Lösning identifierad och praktiskt bevisad för befintligt CI-material
- **Evidens:** CI 47879648152 MP4, 15496 frames och rå TIA, level 9
- **Grundorsak:** Tidigare efterfrågat AV-underlag
- **Alternativ:** Återanvänd och arkivera faktisk CI-video
- **Rekommendation:** Bevara original och audit, utan påstående om ny kontrollspelning
- **Matematisk/teknisk motivering:** 8 119 904 alignade samples, 31440 Hz rå
- **Förväntad förbättring:** Representativ faktisk G1T-video med audio
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** V01 L05
- **Risk:** Låg
- **Övrig påverkan:** G09 L06
- **Praktiskt resultat:** Full decode PASS, 0 near-black, peak <1
- **Acceptansmetod:** Exakt artifact-hash, video/audio synk och oberoende verifiering

## V03 — Naturliga kollisioner med samtliga tre godsvagnar.

- **Klassificering:** Delvis lösbar; kravet behöver omklassificeras
- **Evidens:** G1T pv-nine 17 krascher, 16 lok; grafbevis i collision_reachability.json
- **Grundorsak:** Vid 4 noder efter $8A ligger lok på $8E och lasten töms före kollisionskontroll; yttre $2C tömmer lasten, närmaste pickup 39 noder bort
- **Alternativ:** Naturlig lok/första vagn; märkta fixtures för vagn 2/3; alternativt regeländring
- **Rekommendation:** Begär att MAIN accepterar fixture för strukturellt onåbara fall, ändra inte spelet bara för coverage
- **Matematisk/teknisk motivering:** Båda kartor: $8A→$8B→$8C→$8D→$8E; avstånd yttre hazard från gate minst 38 noder, immunitet 24 ticks
- **Förväntad förbättring:** Korrekt verifieringskrav utan falsk coverage
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** T06 B07
- **Risk:** Medel; oberoende bevisgranskning
- **Övrig påverkan:** U07
- **Praktiskt resultat:** Grafens avstånd verifierade maskinellt, ej full formell CPU-reachability
- **Acceptansmetod:** Oberoende kontroll av bevis; naturlig input för nåbara fall, fixture för resten

## V04 — Mänskligt nybörjartest.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** Ingen human nybörjarkohort
- **Grundorsak:** Agent är inte människa
- **Alternativ:** Blind speltest, tänk högt
- **Rekommendation:** Mät tid till första pickup/leverans, felväxel, förklaring
- **Matematisk/teknisk motivering:** Median/kvantiler med fördefinierade kriterier
- **Förväntad förbättring:** Nybörjarkvalificering
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** U01 U02 U08
- **Risk:** Medel
- **Övrig påverkan:** B07
- **Praktiskt resultat:** Ej genomfört
- **Acceptansmetod:** Rekryterade frivilliga, faktisk spelning

## V05 — Mänskligt experttest och långtidsbalans.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** Ny modell och tidigare balance-verification, ej expertpanel
- **Grundorsak:** Mänsklig inlärning ej modellerad
- **Alternativ:** Experter, längre sessioner, återspel
- **Rekommendation:** Jämför F2/Q2/Q3 med samma instruktion
- **Matematisk/teknisk motivering:** Poäng/h, cap-tid, riskval, retention
- **Förväntad förbättring:** Långtidsbalans
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** B04 B06 B10
- **Risk:** Medel
- **Övrig påverkan:** L06
- **Praktiskt resultat:** Ej genomfört
- **Acceptansmetod:** Faktiska experter och longitudinellt test

## V06 — Test på fysisk Atari 2600.

- **Klassificering:** Kräver separat implementation/test
- **Evidens:** Stella/Gopher är emulering, ingen fysisk konsol tillgänglig
- **Grundorsak:** Fysisk NTSC-enhet, flashcart krävs
- **Alternativ:** Äkta konsol, bildfångst, handkontroll
- **Rekommendation:** Kör fryst kandidat och kontroll-ROM på fysisk NTSC
- **Matematisk/teknisk motivering:** Mät TV-synk, scanlines och input/ljud
- **Förväntad förbättring:** Hårdvarukompatibilitet
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** V01 T01
- **Risk:** Hög osäkerhet
- **Övrig påverkan:** G09 L02
- **Praktiskt resultat:** Ej genomfört
- **Acceptansmetod:** Dokumenterad fysisk enhet, capture och SHA

## V07 — Test av läsbarhet på olika bildskärmar och emulatorpaletter.

- **Klassificering:** Kräver mänskligt test
- **Evidens:** G1T tidigare palettarbete; en faktisk CI-video
- **Grundorsak:** Skärm och palett varierar
- **Alternativ:** Stella/Gopher-paletter; CRT/LCD; CVD
- **Rekommendation:** Testa verkliga och simulerade förhållanden
- **Matematisk/teknisk motivering:** Kontrast och redundans, med subjektiv kontroll
- **Förväntad förbättring:** Läsbarhet över skärmar
- **ROM:** 0 för test
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** G09 U03 V06
- **Risk:** Medel
- **Övrig påverkan:** G01 G08
- **Praktiskt resultat:** Ej genomfört på flera skärmar
- **Acceptansmetod:** Förhandsdefinierad signaligenkänning på varje miljö

## V08 — Slutligt produktgodkännande.

- **Klassificering:** Kräver oberoende verifiering och MAIN
- **Evidens:** AP3 tekniskt accepterad med begränsningar; G1T experiment
- **Grundorsak:** Forskningsmandat ej produktbeslut
- **Alternativ:** Frys, kvalificera, användartesta
- **Rekommendation:** MAIN beslutar först efter separat implementation och verifiering
- **Matematisk/teknisk motivering:** Hårda acceptansgrindar före Pareto-preferens
- **Förväntad förbättring:** Ingen falsk release
- **ROM:** 0
- **RAM:** 0
- **CPU:** 0
- **Beroenden:** V01–V07
- **Risk:** Hög
- **Övrig påverkan:** Alla
- **Praktiskt resultat:** Inte auktoriserat
- **Acceptansmetod:** MAIN uttryckligt beslut efter verifiering

