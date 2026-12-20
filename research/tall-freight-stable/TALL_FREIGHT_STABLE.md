# WRONG TRACK! – TALL FREIGHT STABLE

**Separat speltestkandidat.** Ingen merge, release eller produktpromotion. Atari/RetroN 77 på fysisk hårdvara och oberoende slutverifiering: NOT_RUN.

| | Identitet |
|---|---|
| Källcommit | a53a4ce1d7441fc1467cbf3d10eede4747c0dc59 |
| Kandidat, SHA-256 | d9d7c64c3d30285abcf2692c8479d75854bfc9ab29420383488523cb1a5e5e25 |
| Format | NTSC F6, fyra banker om 4 096 byte, 16 384 byte, 128 byte RAM |
| Fryst referens | TALL VIOLET FAIR, commit 016179832c8d80601bd05cd2a0293095d94cdf85, SHA-256 a2b2f3e58b4838750048e854f70f7daca1b6d0961168c27049229793be7fe851 |

Två rena, byteidentiska DASM-byggen. Ett ytterligare bygge från den hämtade GitHub-commiten matchade båda. Faktisk SMOKE_PASS med godkända DASM, Stella och Gopher2600 samt den gemensamma X11-hjälparen. Alla jämförelser kördes mot själva spel-ROM:arna med controllerinput; ingen RAM-injektion.

## Vad som har ändrats

- **Form:** Den förra P/Q-tabellen tog bort en av kroppens två PF-celler i vissa täta maskkombinationer. Nu väljs alltid en fast cell om fyra färgklockor, med fyra ockrafärgade linjer inom ett åtta scanlines högt TALL-fotavtryck. Det gäller fria och kopplade vagnar. De nedersta fria ankrena flyttades upp två bildlinjer enbart i ritkoordinaterna så att TALL inte kapas längst ned. TIA-färgerna är orörda. I 895 jämförda bildrutor var rälsens, de stängda bommarnas och lokens färgmasker byteidentiska. Bildanalysen följer 3 727 vagnobservationer; 3 620 gav alla 16 förväntade ockrapunkter. Övriga omfattar faktisk lokskymning, samsittande objekt, och rutor där observatörens post-state inte är hela ritlistan. Det är ingen garanti om synlighet vid exakt fysisk skymning.
- **Rörelse:** Enkel PF-cell på jämn åttaklockorsdelning inom varje skärmhalva, med tolv klockor i skarven. I det korta rörelseprovet sågs 85 icke-nollförflyttningar på åtta och fyra på tolv. Språnget mellan PF-lägen finns kvar. Flyttningen är inte lika mjuk som lokens finpositionering. Inga ändrade fysiska avstånd, kollisionskoordinater, lokhastigheter, AI eller spelregler.
- **Ljud:** När den ordinarie tonen för upphämtning blockeras av en pågående högprioriterad effekt hörs en kort tonfras på motorkanalen (upp till sex bildrutor). Motorljudet avbryts under själva frasen. Den andra TIA-kanalens effektskrivningar är identiska i register, värde och absolut timing i de parade native-proven. De två ursprungligen saknade signalerna (referensens spelhändelser vid ruta 758 och 894) bekräftades specifikt. Samtliga 80 blockerade upphämtningsögonblick i native-testet gav en ny signal; 78 fulla fraser och två fyrarutorsfraser som avbröts när matchen tog slut. Samtidiga upphämtningar delar signal; ingen individuell ljudkö per vagn. Volymtopparna i videos ljudmaterial låg på 23 703 av 32 767 i båda jämförda PCM-strömmarna.
- **Synlighet och färgblandning:** Vald form använder 28,9 % mindre total ockrayta i 895-rutorsprovet, en medveten kompromiss för att täta vagnar inte ska bilda ett enda brett fält. Ett enkelt digitalt närhetsmått i det isolerade rörelseurvalet: andelen ockrapunkter intill räls var 37,3→19,7 % horisontellt men oförändrat 100 % vertikalt. Det är inte en mätning av faktisk färgupplevelse. Vertikal blandning kvarstår. Rälsen vid vagnläget är ibland åtta klockor bred och täcker då båda möjliga PF-cellerna; att flytta vagnen vid sidan av rälsen vore mer missvisande än förbättrande.
- **Nya vagnars start:** Renderingsförsöket skrev in vagnens nya koordinater direkt när en plats valts. I det parade referensprovet blev den observerade visningen inte tidigare: byggd variant förkastad, ingen ändring av RNG eller spawnväg. I de 10 identifierade ersättningarna i den ursprungliga uppspelningen observerades tre inom nästa bildruta, fyra inom två; tre kunde inte visas entydigt med samma pixelmått inom fem rutor på grund av skymning/områdesmätning. Ny, kvalificerad lägre latens kan inte påstås.

## Utvecklartester

- Stella: 112 977 fulla 262-rasterbildrutor. Gopher2600: 99 980 fulla 262-rasterbildrutor. Samma ROM i båda. Parat mot referensen med fyra långa ordinarie speluppspelningar; riktade START/SELECT/RESET-prov i Stella. Jämförde spel-RAM och hela lokpositioner, riktningar, tid, poäng, liv, RNG och godsstatus; endast presentationsbiten för extraton maskades i detta spel-RAM-intervall. Kompletterande bildprover utanför spel-RAM kontrollerade faktisk rendering.
- Maximalt nio vagnar och två aktiva lok: 1 270 Stella-rutor respektive 973 i Gopher-proven. Båda loken visades lika ofta vid exakt överlappning (Stella: 6 800 vardera, Gopher: 6 477 vardera). Samtliga 10 920 bildrutor i den sammanhängande spelvideon hade matchande native lokmasker mot referensen.
- Gopher: 132 011 exakt matchande skrivningar till effektkanalen. Skyddade RAM-markeringar intakta, högsta uppmätta stackdjup 7 byte. Lägsta observerade VBLANK-/overscan-INTIM båda 2 vid mätpunkterna. Bankväxlingar följde F6-hotspots. Inga tidsgränser höjda; ingen ny RAM-byte. De två tunna tidsmarginalerna är observerade, inte ett analytiskt bevis för varje tänkbar spelställning.
- Faktisk, obruten tvåspelarvideo 182 s / 10 920 bildrutor med autentiskt TIA-ljud. Skärmbilder före/efter med identiska controllerinputs och samma bildrutanummer. Videoformatet är 60 fps, källan har intern Stella BGRA och Stereo 31 440 Hz, MP4-ljudströmmen är AAC på 32 kHz.

## Förkastade försök

1. **Bredd 8 överallt:** tog bort den grannberoende masken, men gav många 12–24-färgklockors ihopvuxna ockrafält. I 895-rutorsprovet bland annat 858 löp på 16 klockor. Såg ut som en lång vagn där separata vagnar behövde kunna räknas.
2. **TALL utan snabbare Painter:** på den naturliga tvåspelartapen 2-419-1-1 uppstod 263 scanlines vid ruta 3 636, även om den enklare tapen inte visade felet. Korrigerad genom att behålla index och mask i registren och undvika upprepad omladdning; omtestad på det ursprungliga vittnet och i slutregressionen.
3. **Första ljudköversionen:** nästa bildruta kunde bli 263 scanlines när den väntande tonen rensades och motorrutinen kördes i samma tidsfönster. Fem avvikelser i 5 000 Gopher-rutor och även reproducerat i Stella. Korrigerad genom att rensa på sista tonrutan, inte i en separat väg före normal motorton.
4. **Direkt visuell återplacering:** byggd, men ingen tidigare första synlig bildruta kunde påvisas. Den publicerade kandidatens spawnlogik berörs inte.
5. **Ombyggnad av tät kernel, positionsflicker och skuggad finposition:** genomgång av befintliga negativa försök och 30-trickregistret (RESEARCH_30.md) visar en olöst timing-/resurskonflikt. Ingen ny experimentell bildruteflimring i denna ROM.

## Reproduktion

Underlaget inkluderar källfiler, byggskript, listningar, kontrolltaper, passiva emulatorverktyg, kompletta spår (TSV), ljud-/bildmätningar, autentisk leveransmedia samt SHA256SUMS.txt. Följ REPLAY.md. Spelbar utvecklingskandidat, inte en officiell ny version.
