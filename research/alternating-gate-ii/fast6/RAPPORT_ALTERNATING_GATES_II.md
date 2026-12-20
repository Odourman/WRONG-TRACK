# WRONG TRACK! · ALTERNATING GATE IMPLEMENTATION II

**Emulatortestad spelkandidat för NTSC F6. Ingen merge, release eller produktpromotion.**

- ROM: `WRONG_TRACK_ALTERNATING_GATES_II_NTSC_F6.bin`, 16 384 byte, fyra banker om 4 KiB.
- SHA-256: `eac5a586c3c639fcf30c255533a4cb60cf41e761f496935882045aac6f834cf3`.
- Utgångspunkt: fryst helspelsversion `a1b3c6c03c8f27d73c3dd8ad3a6b2b26dd65f302`. Oförändrad referens; tidigare varianter är kvar.
- Exakt källpatch: `bd56f224e2ff84a7442dac70ab8941159fb39d98`. Hela källkoden och båda jämförda byggidentiteterna ingår i paketet.

## Spel och bomsekvens

Båda bommar växlar tillsammans: helt öppet → inre spår stängda (66/72) → exakt samma öppna position → yttre spår stängda (64/74). Nominellt 221/51/221/51 bildrutor vid fri passage, dvs. 13/3/13/3 tick à 17 bilder. Upptaget eller reserverat tilltänkt stängningsspår håller kvar öppet läge till nästa tick. Aktivt spår väljs symmetriskt för båda tågen, även vid godskoppling och skada. De två öppna lägena har exakt samma raster, PCM och regler så länge bommarna är öppna; nästa stängning väljer avsiktligt olika spår.

Jämförbara verkliga Stella-bilder med samma spelstatus visade att stängning endast ändrar bomområdet. I det lugna scenprovet hamnade röda pixlar på de valda spåren och aldrig på det andra paret. Vid maxlast (två lok, nio vagnar) behåller bommen sitt violetta fotavtryck där det befintliga färgskyddet kräver det; ingen ockrafärgad vagnpixel flyttades, tillkom eller försvann i den matchade jämförelsen. Skärmbilderna skiljer natural replay från styrda jämförelsetillstånd.

## Kvalificering på exakt ROM

| Prov | Resultat |
|---|---|
| Godkänd gemensam verktygskedja | Faktisk SMOKE_PASS, inklusive X11-capture; två byteidentiska DASM-byggen |
| Långtest Gopher2600 v0.55.0 | 1 000 000/1 000 000 mogna bildrutor med exakt 262 rasterlinjer; åtta verkliga joystick-/panelrepriser |
| Stella, båda tidigare felrepriserna | 250 000/250 000 mogna 262-radersbildrutor |
| Fyra riktade repriser | 99 980 mogna 262-radersbildrutor per emulator |
| Jämförbar visuell regression | 99 980/99 980 hela Stella-bildrutor identiska mot CP1 på dessa fyra repriser, inklusive TIA Ball/PQ och de tidigare avvikande vagnrutorna |
| Tidsatt ljudregression | 379 778 exakt identiska Gopher-TIA-registerskrivningar inklusive cykelposition, CP1 mot denna ROM på samma fyra inputband |
| Naturliga bombevis | 3 667 tickbeslut, 90 hållna försök, 220 stängningar, 26 faktiska korrekt beräknade bomträffar; 10 679 maxlastbilder i långprovet och maxlaststängningar A/B 2 / 4 |
| Isolerade native-enhetsprov | 1 664/1 664 stängningsbeslut, 192/192 kopplingsbeslut, 5×225/225 mogna ramar vid riktad felreproduktion |
| RESET och SELECT | Fyra åtgärdsfall från stängd B, 1P och 2P: öppet A utan rasterfel |
| Stack, RAM, bankning | Högst 7 stackbyte observerat; F6/F7 är den befintliga renderarpekaren, ingen ytterligare RAM-allokering eller timerförändring |
| Resultatskärmen | Poängvinnarnas faktiska lokfärger och oförändrad neutral oavgjort; naturliga 1P/2P-resultat samt ett isolerat 1P-färgprov med endast poängen ombytta |
| Verklig video | 182 sekunder i normal emulatorhastighet med autentiskt TIA-ljud |

De fyra korta naturliga passen matchade CP1:s skyddade spelstatus och ljud. Den frysta äldre ROM:en har naturligtvis inte den nya bomregeln och förväntas därför avvika där bommarna avsiktligt ändrar spelarens väg eller träff. Separat jämförelse av de två öppna lägena och det stängda spårets lokala grafik använder exakt samma renderingsstatus. Vagnrörelse och skenbara extra vagnar ska inte bedömas genom att räkna färgpixlar från olika speltillstånd.

## Förkastade försök och begränsningar

- Den första historiska implementationen föll på verklig rastertiming ([rapport](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7757490419)). Kod och tidigare kandidater förblev orörda.
- CP1 fick 999 984 godkända mogna ramar av en miljon. En alltför sen uppställning av TIA-objekt följdes av en missad RIOT-nollavläsning; separat överskridande i overscan efter händelsehantering gav enstaka 263-radersramar. Båda huvudfallen reproducerades med faktisk input i två emulatorer.
- FAST5/CP2 tog bort rasterfel i de riktade proven men flyttade tidpunkten för adaptiv vagnplanering. 54 bildrutor skilde sig i ett 99 980-bilders prov, fyra med färre ockrapixlar och ändrad position. Därför förkastades CP2 som kandidat. FAST6 behåller den globala anrops- och sorteringstimingen, förenklar första skrivningen endast när tomma renderingsmasker måste byggas och kortar den semantiskt identiska skrivningen av frånvarande vagnar efter händelsekoden.
- Inga fysiska Atari-, TV- eller RetroN 77-mätningar och ingen separat oberoende slutverifiering. Videon, råpixlarna och ljudet kommer från riktiga ROM-körningar i emulator, inte från verklig cartridge-hårdvara.

Reproducerbara steg, råa register-/RAM-loggar, inmatningsband, SHA-256-manifest och separata negativa underlag finns i arkivet.

