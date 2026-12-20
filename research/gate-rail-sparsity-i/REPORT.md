# WRONG TRACK! · GATE VISUAL SYMMETRY I

**Speltestkandidat. NTSC F6, 16 384 byte. Ingen merge, release eller fysisk hårdvaruverifiering.**

- ROM SHA-256: `7eb179b1bfdaa38b8dde3ebebdb5d19c278934f99ed66bdafe7a2b099bd0b5d7`
- Fryst bas: GATE RAIL SPARSITY CORRECTION I, källcommit `c30ae2b4de517b1ce58b6cca79432820d159785a`, ROM SHA-256 `64047943c2b807c69a9ffcca54a2fc283698011fce13f942a35c920e91e9d211`.
- Gles räls I, FAST6 och äldre ROM-versioner är oförändrade.

## Ändringen

Yttre bomformen är nu en exakt spegelbild av den inre på var sida om stationen. Det röda huvudstrecket är 16 färgklockor långt och en rasterrad högt för båda formerna. Ytterarmens grafiska fäste ligger fyra färgklockor längre ut än tidigare, så det kortare strecket fortfarande ligger över rätt spår. Inga spår, noder eller kollisionskoordinater har flyttats. Blå extralinjer runt ytterarmen har tagits bort; kvar finns samma korta stöd som vid innerarmen.

I bank 0 ändrades endast sex PF1-tabelldata i `GateOuter` (`$F57E–$F583: F8 F8 F8 08 C8 08 → 30 F0 30 10 10 10`). Den nya koden är oförändrad utanför maskvärdena; inga extra CPU-cykler och inga ändrade registertider. Det inre spåret förblir glesrälsat även när ytterbommen är stängd. Alla färger, gleshet och godsskydd behålls.

## Provat på den exakta ROM:en

- Alla fyra faser med faktiskt raster från Stella och Gopher2600. De båda öppna lägena och det inre stängda läget är bildidentiska före/efter. Speglingen av ytterarmens pixelform verifierades i båda emulatorerna; rött färgvärde `$44` oförändrat.
- Matchade Stella-scener med och utan maxlast (två lok, nio vagnar) visade samma öppna spår i samtliga relevanta faser. Inga godspixlar ändrades. Vid last i bomområdet gäller fortfarande befintligt färgskydd.
- Fyra naturliga joystickrepriser i både 1P och 2P gav **99 980 mogna 262-radersbilder per emulator**. Spelstatus och bomfaser matchade basen. **379 778 tidsatta TIA-ljudskrivningar** och jämförd PCM matchade exakt. Bildskillnaderna i 5 374 Stella-bilder begränsades till ytterbommarnas eget område; inga andra bildpunkter ändrades.
- Fem tidigare timingvittnen: 225/225 mogna ramar vardera vid 262 rader. Högsta observerade stack: 7 byte. SMOKE_PASS med godkänd kedja och två byteidentiska riktiga DASM-byggen. Ingen fysisk Atari-kvalificering och inget nytt miljontest för denna lokala dataändring.
- **182 sekunder** sammanhängande gameplay från den nya ROM:en i Stella, 60 bilder/s med autentiskt TIA-stereoljud. Videon drivs av joystickband, inte injicerade faser.

Evidenspaketet innehåller byggbar källa, testskript, råloggar, före- och efterbilder, video och SHA-256-manifest.

