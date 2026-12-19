# WRONG TRACK! | COLOR REDESIGN

**Rekommendation: TALL KONTRAST.** Fria vagnar behåller WHITE TALL:s höjd och får ljus gulockra mot blå räls. Lok 1 är rödorange, lok 2 turkosgrönt. Stängda bommar visar rött där det inte kan färga gods; när gods överlappar bomzonen växlar kodens bommarkering tillbaka till ockra, så bommens form fortfarande anger läget. Ingen avsiktlig blinkning.

| Spelbar variant | Godsfärg / bom | ROM SHA-256 | Exakt källcommit |
|---|---|---|---|
| TALL KONTRAST | Ljus gulockra, skyddat rött vid stängt | 3e864f525dfd615a6f37d9db824e791ed7837f08f0265acf75d63f210cb08 | [e070ddc](https://github.com/Odourman/WRONG-TRACK/tree/e070ddca5bbd796e50cda3fb66e724f6bf004a4d) |
| TALL TROGEN | Något mörkare mål-ockra, samma bomskydd | 55e830baec707144f94ed8709d146ddfab63dee961162b292d61c28478e86402 | [1382f8c](https://github.com/Odourman/WRONG-TRACK/tree/1382f8cf09620681d7d95fa7105d4417dc4843e3) |
| TALL OCKRABOM | Bomdetaljer alltid ockra, blå räls | 1c02f6e599ec73d1e9059dacff159e51c41d41ae95c39bebe2964feb53eb1808 | [fcf56cf](https://github.com/Odourman/WRONG-TRACK/tree/fcf56cf34bb56b9160787dc6210609844890f48b) |
| TALL DELAD | Gods och hel bomzon i gemensam ockra; djupare blå | 0d4aaba9dcc4e962036f53fadfe6088ef4a626aab0a9fd059092e78cd8b63fe4 | [e74b506](https://github.com/Odourman/WRONG-TRACK/tree/e74b506cc94857da9d6428ab92a0eab979c0a951) |

Alla leveransalternativ är 16 384 byte NTSC F6, fyra banker, 128 byte RIOT-RAM. WHITE TALL, WHITE STABLE och ursprunglig G är oförändrade. Inget byte av regler, AI, svårighetsgrad, start eller resultatfunktion. Ingen merge, release, fysisk eller oberoende slutkvalificering.

## Simulatorfärger, inte idealiserade färger

Alla 128 färgkoder mättes från en 6507-ramp körd i Stella med NTSC-standardpaletten. Digital luminanskontrast är beräknad från de faktiskt avlästa RGB-pixlarna. Den är inte ett läsbarhetsvärde för analog TV och inte ett mänskligt speltest.

| Objekt | Målfärg | TIA | Uppmätt RGB | Luminanskontrast mot svart |
|---|---|---|---|---:|
| Lok 1 | #FF4D00 | $36 | #C0612F | 4,99:1 |
| Lok 2 | #009688 | $B6 | #379576 | 5,72:1 |
| Räls | #4D88FF | $98 | #4980CC | 5,24:1 |
| Gods, KONTRAST | #A58A43 | $FA | #CDAF4A | 9,83:1 |
| Gods, TROGEN | #A58A43 | $F8 | #B4963B | 7,37:1 |
| Stängd bomdetalj | Röd | $44 | #B12827 | 3,20:1 |
| Bakgrund | #000000 | $00 | #000000 | — |

KONTRAST ger **1,87:1** i luminansskillnad gods–räls, mot **1,41:1** i TROGEN, med samma relativt mättade blå. Mörkare blå $96 och $F8 gav 1,93:1 men gjorde rälsen svagare. Jag väljer hellre högre luminans i godset än att tona ned spåret. Tidigare vitt gods lyste starkare mot svart; gulockra ger den nya färgidentiteten men det motiverar det något ljusare $FA-valet, inte ett påstående att alla färgseende spelare föredrar det.

## Bommar, delade resurser och oavsiktlig färg

Hel gemensam ockrazon, blå zon, blå bas/ockra detalj och ockra bas/blå detalj byggdes i native. De två senare behandlar befintlig jämn/udda bomgeometri, inte påhittad exakt separat mask för varje fysisk stolpe. Blå helzon var svårast att urskilja. Gemensam ockrazon gav tydlig form i vissa lägen men färgade även angränsande räls; därför är den en jämförelsevariant, inte förstahandsvalet.

Villkorslös röd bom gav **216 rödfärgade godspixlar i 13 bildrutor**. I ett matchat 5 000-bildrutorsprov kontrollerades en separat diagnostisk ROM med tomma godsritmasker, utan avvikelse i jämförd spellogik. Den skilde exponerat gods från räls/bom. Guardad röd variant gav **0 rödfärgade godspixlar i provet**; röd bomdetalj visades ändå i 699 bildrutor, mot 714 utan skydd. Skyddet kan avsiktligt välja ockra även om enbart del av det delade spannet är upptaget. Formen på bomarmen förändras inte. Samma guard och rasterlayout används i ljusare KONTRAST. Godsets TALL-geometri och spårens/logiska interaktionspunkter är bevarade. Båda lokens score- och livsfält använder ägarfärgen i gameplay; titel/resultat behåller sina ordinarie färger och beteenden.

## Faktisk teknisk vinst och kostnad

Vid 31 matchade maxlastbilder (2 lok, 6 kopplade + 3 fria vagnar samtidigt) gav WHITE TALL 132 COLUPF-skrivningar per bild, DELAD 127, och de separata armfärgerna 137. DELAD sparar fem PF-skrivningar i öppet läge och tre i stängt. Två nya lokfärgsskrivningar per aktiv bild ger netto tre respektive en färre TIA-färgskrivning än WHITE TALL. Det är en vinst i den synliga bomkerneln, inte ett generellt påstående om lägre total CPU: nya lokfärger och gardering kostar förberedelse i VBLANK. I matchade öppna maxlastbilder flyttades senast observerade WSYNC från färgklocka 154 till 148 i DELAD (två CPU-cykler tidigare); i det stängda stickprovet var den 148 i båda. De uppdelade varianterna undviker däremot att färga hela bandet som gods. En fasbaserad variant med ännu färre lokfärgsskrivningar byggdes men fick pixelavvikelser och levereras inte.

Ingen extra permanent RAM. Färgval använder den befintliga renderingsscratchytan; uppmätt maxstack 7 byte. 375/253/283 ROM-byte ändras i Bank 0 för guardad/uppdelad/delad variant mot WHITE TALL; inga ändringar i de andra tre bankerna. Kontrastvarianten ändrar endast två färgoperandbyte mot TROGEN, ingen ny logik. Observerad minsta INTIM-marginal: 8/2 för guard (VBLANK/overscan), 9/2 för uppdelad och delad. Det är faktisk spårmätning, inte ett formellt WCET-bevis.

## Kvalificering och material

- Ny faktisk SMOKE_PASS med godkänd gemensam toolchain. Två rena och byteidentiska DASM-byggen per leverans-ROM, från publicerad källcommit.
- Per leverans-ROM 49 990 mogna native Gopher2600-bildrutor vid 262 rader, 48 505 aktiva, inga RAM-guardavvikelser. Tolv avslut. Spelrelaterat RAM och 216 070 ljudregisterskrivningar överensstämde med WHITE TALL, även i rasterrad och klockläge. Standard F6-kontroll. 31 naturliga observerade maxlastbilder i banden.
- Nio riktade Stella-prov per leverans-ROM, 26 571 mogna bildrutor, inga raster-/guardfel eller avvikelser i jämförda spelvärden. Fångade styrning, SELECT/FIRE, aktiv RESET och resultat/återstart. Spelvideorna innehåller faktisk Stella-rendering och tvåkanalig TIA-PCM från samma input.
- Originalhöjd byggdes och jämfördes. TALL valdes enligt ägarens uttryckliga preferens och håller färgen på tre aktiva rasterrader utan flimmer. Se COLOR_TRICKS_30.md för samtliga 30 teknikbedömningar samt P/Q-, TIA- och forskningsreferenser.

Nästa steg: provspela KONTRAST på RetroN 77. Prova främst godsvagnar vid bom och växel. Jämför med TROGEN om den ljusare ockran ser för gul ut på den fysiska skärmen. Mänsklig upplevelse och fysisk visning är inte verifierade här.
