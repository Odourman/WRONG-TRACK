# WRONG TRACK! | Designavvägningar

## Svårighetsgrad och rättvisa

Brädet har 56 giltiga noder och 60 dubbelriktade spårkanter. Spårgrafen och det fasta kandidatfältet för gods är symmetriska vid 180 graders rotation. Även startuppställningar, bommar och de två stationstillfarterna byter plats under rotationen. Detta bevisar spelplanens symmetri, inte att alla kollisioner eller alla enskilda slumputfall är identiska mellan spelarna.

Samtliga 255 icke-nolltillstånd i den befintliga godsslumpen cyklar igenom exakt en period. Den implementerade rangformeln överensstämde med heltalsprodukten för samtliga 4 096 undersökta kombinationer. För varje poolstorlek skiljer mängden frön bakom de olika rangerna högst ett. Om tre gods dras från den faktiska startpoolen fås 162 olika oordnade uppställningar. Vissa rotationspar skiljer upp till sex av de 255 starterna, så vi påstår inte perfekt seed-för-seed-spegelrättvisa.

Ett tidigare utvecklingsbygge gav 0 av 16 vinster mot datorn för slumpmässiga styrkommandon. En lokal ruttplanerare vann 11 av 23 med sex oavgjorda, och en mer försiktig variant vann 2 av 11 med fyra oavgjorda. I tvåspelarkörningen med blandade strategier växlade testharnessen plats efter match; platserna fick 8 respektive 7 vinster över 15 matcher. Det är ett stöd för att vägval spelar roll, inte en uppskattning av mänskliga vinstchanser. Den överförs inte automatiskt till nästa ROM-hash. Två försiktiga deterministiska agenter kan fastna i en lång period utan poäng. Vi införde därför varierade kontrollmönster i testet, inte något dolt tvång som avslutar spelarnas matcher.

## Presentation och ljud

Ny titel, synligt spelarval, resultatpanel och två faktiska slutpoäng ersätter de tidigare otydliga rutinerna kring start och avslut. Den befintliga spelplanens silhuetter, lok och centrala station bevaras. Startvissla och bomstängningssignal är TIA-ljud; motor, kollision, påkoppling, leverans och matchslut har kvar sina separata funktioner.

Fyra korta försök att färglägga gods separerat från järnvägen betraktas inte som färdiga: två hade mätbar påverkan på bildens konturer och två överskred rastergränsen. Den äldre FR1-W är en bunden jämförelse, inte en färdig port till denna kombinerade kandidat. Alternativa bommar undersöktes i de tidigare AG1-resultaten. De uppmätta när-bom-felen för det försöket är inte ett generellt omöjlighetsbevis, men de motiverar inte att ersätta det läsbara och tekniskt stabilare befintliga systemet utan ny kvalificering.

Inga ovillkorliga slutsatser om fysisk NTSC-hårdvara eller mänsklig spelkänsla dras från emulatorer eller agenter.
