# WRONG TRACK! | TALL VIOLET

**Status: speltestkandidat, ingen merge eller produktpromotion.** Utgångspunkt: kvalificerad TALL KONTRAST, källcommit e070ddca5bbd796e50cda3fb66e724f6bf004a4d, ROM SHA-256 3e864f525dfd615a6f37d9db824e791ed7837f08f0265acf75d63f210510cb08. TALL VIOLET är en separat NTSC/F6-ROM om 16 384 byte, källa 79ae49fe24fa413277d7b6af5d6d4a48df365b4f, ROM SHA-256 a2b2f3e58b4838750048e854f70f7daca1b6d0961168c27049229793be7fe851.

## Endast rälsens färg

Källan för TALL DELAD bekräftar blåviolett TIA $8C. Två omedelbara operander i bank 0, vid ROM-offset $020B och $0B8B, ändras från $98 till $8C. De skriver rälsens färg till COLUPF i ordinarie respektive bomzonens rälsritning. Observerad Stella-standardpalett: $98 = #4980CC, $8C = #6A75EE. Alla övriga 16 382 ROM-byte är identiska med KONTRAST. Inga lager, gemensamma ockrazoner, former, godsfärger, lokfärger, signalvillkor eller funktioner har överförts från DELAD.

## Native regression

- Godkänd gemensam toolchain: ny faktisk SMOKE_PASS. Byggde om KONTRAST byte för byte från källan. Två rena DASM-byggen av VIOLET matchar, inklusive en separat ren återbyggning från publicerad commit.
- Stella: 3 300 mogna matchade bildrutor från båda spellägena, identiska controller-tapes, raster, RAM och PCM. Jämförde varje aktivt utlämnad RGB-pixel i bildbufferten; av 120 384 000 RGB-pixelpar ändrades 5 795 073, samtliga från rälsblått till rälsviolett. Enspelarbandet innehåller 31 naturliga maxlastbilder med två lok, sex kopplade och tre fria godsvagnar. Jämförelsebilderna inkluderar öppen bom, rött stängt bomläge och gods nära bom. Fyra separata Stella-omspelningar av SELECT, resultat, RESET under spel och återstart: ytterligare 12 997 mogna bildrutor utan skillnader i raster eller RAM och utan guardfel.
- Gopher2600: två spelband med 10 000 bildrutor per läge, varav 19 990 mogna bildrutor sammanlagt och 19 351 aktiva. Beräknade raster-, timer- och bankräknare identiska. 262 rader på varje mogen bild, samma RAM och 86 076 TIA-ljudskrivningar byte för byte i loggen. Observerad maxstack 7 byte; inga guardfel. Minsta observerade INTIM 8/2 i VBLANK/overscan.
- Spelvideo: 2 400 riktiga Stella-bildrutor vid 60 fps, 40 sekunder, med samma ROM:s emulerade tvåkanaliga TIA-ljud. PNG-paren är uttagna från exakt samma controller-tape och bildruteindex; endast närmaste-granne-skalning och bildtexter har lagts till.

Hårdvarukontrakt och föregående kandidater är bevarade. Inga ändrade timers eller RAM-allokeringar. Inget fysiskt RetroN 77-prov genomfört för VIOLET.

## Reproduktion

Bygg den länkade källcommitten i development/autonomous-final med godkänd DASM och build.sh. I paketet ligger oförändrad bas-ROM, ny ROM, de enda källdifferenserna, banklistningar, symbolfiler, SHA-manifest, testverktyg, input-tejper och råloggar. Gopher-omspelaren länkar upstream 1b07252776ad92011bfcc3cb7a3fae524f5e1133; passiva Stella-observatören är samma som i KONTRAST:s tidigare kvalificering, med SHA-256 82a500026eb13e0c8e5df989b7aaf4b3d252a9b0ccb1bb4b587aa597488d9f9c. Filma med tools/stella-replay.py och WT_MEDIA=1 tillsammans med en av de två bildtestsekvenserna.
