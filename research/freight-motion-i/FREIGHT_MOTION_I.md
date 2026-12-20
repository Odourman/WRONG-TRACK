# WRONG TRACK! – FREIGHT MOTION I

**Kvalificerad som separat speltestkandidat i emulator.** Ingen merge, release eller produktpromotion. Fysisk Atari och oberoende slutverifiering: NOT_RUN.

| | Identitet |
|---|---|
| ROM | NTSC F6, 16 384 byte, 128 byte RAM |
| ROM SHA-256 | `901e2eda40b857be2e78ba71e26af5c1c0f75ad5ebceb457cb04f78cdde64d29` |
| Källcommit | `d16556faf22311c02a341b90e277ac5f0aa549d6` |
| Fryst referens | TALL FREIGHT STABLE, källcommit `a53a4ce1d7441fc1467cbf3d10eede4747c0dc59`, ROM SHA-256 `d9d7c64c3d30285abcf2692c8479d75854bfc9ab29420383488523cb1a5e5e25` |

Två rena DASM-byggen från den hämtade GitHub-commiten gav samma bytes som leverans-ROM. Faktisk SMOKE_PASS med gemensamma Atari 2600-utvecklingsverktygen och X11-hjälparen. Parningsproven utgår från den tidigare verifierade binären, inte ett förändrat referensbygge.

## Vad som faktiskt blev mjukare

Den främsta kopplade vagnen kan ta ett riktigt extra mellanläge på ett horisontellt spår. Färgen och den fyra färgklockor breda, åtta scanlines höga TALL-formen behålls. Det är ett verkligt nytt läge på spelplanen, inte flimmer, efterbehandling eller ett nytt logiskt steg. Lediga vagnar, vertikala vagnar och övergångens ändpunkter ändras inte. Lokens koordinater, regel- och kollisionsräkningen, bomskyddet och växlingen vid exakt loköverlappning är orörda.

| Uppmätta horisontella förflyttningar i matchat, fullt synligt 895-rutorsurval | 4 px | 8 px | 12 px |
|---|---:|---:|---:|
| Fryst TALL FREIGHT STABLE | 0 | 72 | 2 |
| FREIGHT MOTION I | 12 | 66 | 2 |

Sex verkliga 8-pixelshopp i detta urval blev 4+4. Exempel: bildrutorna 189–193 på samma styrtape visar 24→20→16 i stället för 24→16. 30 jämförda bildrutor ändrades. Inga ändrade bildpunkter utanför den ockrafärgade vagngrafiken. I 20 av bilderna översattes alla 16 synliga vagnpixlar exakt ±4; i de övriga ändrades den redan synliga skymningen när vagnen flyttades framför eller förbi ett lok.

Den nya fina vägen är **selektiv**. Den gäller högst en vagn vid samma tidpunkt, bara när hela TALL-fotavtrycket har en entydig plats i renderingsschemat och det finns tillräcklig rittid. Vid trängsel får spelaren kvar referensens grövre rörelse snarare än en försvinnande, smalare eller blinkande vagn. 5 061 Gopher-rutor visade ett faktiskt mellanläge (5,2 % av de observerade aktiva ritrutorna); 2 573 på vänster och 2 488 på höger skärmhalva. 973 native-rutor nådde nio vagnar och två aktiva lok; i tre av dem användes mellanläge. Stella nådde maximal belastning i 1 270 rutor, varav fyra med mellanläge. Korsningar där en hel vagn inte kan flyttas utan att påverka andra lämnas orörda. Inga anspråk på mjuk vertikal rörelse, på lösta 12-klockorshopp i mitten eller på full omslutning av kurvor.

## Teknisk lösning och avvägningar

Atari TIA:s playfield har fyrfärgklockors upplösning. Föregångaren använde huvudsakligen varannan sådan cell för att behålla separata vagnformer. Här används åtta lediga koder i befintliga P/Q-tabeller; varje kod motsvarar en enskild vagn i den tidigare oanvända cellen inom samma plats. Den synliga kärnan skriver TIA på exakt samma sätt. Före bildritningen förskjuts en hel vagn; en liten tillfällig markering ligger i de oanvända sista högerspannen och återställs innan omritning. Långprovet kontrollerade varje sådan kod mot metadata, att hela spannet är åtta linjer och att intilliggande tåg och vagnar behåller sina data. Inget nytt RAM eller nya timerladdningar.

Konservativ enumeration från ROM:ens spårgraf och varianter av trevagnsordningar: 168 sträckföljder, 17 faser, två självständiga tåg och alla delmängder av möjliga fria vagnplaceringar för respektive rasterhöjd. Resultat: 189 möjliga grundmasker, högst sex redovisade färgceller i en halvbreddsmask. De åtta koderna med exakt sju satta bitar förekom inte i den konservativa modellen. Native-mätningen såg högst fem grundceller i testkampanjen. Modellens konstruktion och körbara test finns i `tools/paths.py`.

| Alternativ | Utfall |
|---|---|
| Fri omräkning för alla vagnar (fine-a/fine-b) | Förkastad. Mer arbete i VBLANK orsakade rasteravvikelser och därefter avvikande spelprov. |
| Aggressivare låg tidsgräns (fine-f-mid) | Förkastad. Gav fler mellanlägen men åtta rasteravvikelser i den långa 1–271-körningen. |
| Kontroll av alla vagnar med stramare tidsgräns (fine-f-all) | 99 980 jämförda Stella-rutor med korrekt raster. Den dyrare kontrollen gav 4 958 mellanlägesmarkeringar i de fyra långa tapen, jämfört med 5 060 för vald lösning. Ingen Gopher-slutkvalificering av den alternativa ROM:en. |
| Alternativrutor/flimmer för interpolation | Ingen sådan effekt i leverans-ROM:en. På tät spelplan riskerar växling mellan två lägen att få vagnen att se delad ut, och över en hel bildruta flyttar det inte TIA-pixeln till en verklig mellanposition. |
| Adaptiv P0/P1- eller missilmultiplexning | Bedömd mot tidigare täta native-försök. Kan teoretiskt ge finare än fyra klockor, men skulle behöva nya positionerings- och färgbyten i samma rader som båda loken och bommarna. Inte kvalificerad för oförändrad form, färg, spelinformation och timing med nio vagnar. |
| Full högupplöst PF-lista | Fyra oberoende PF-byte plus gräns per spann i stället för tre. Kräver upp till 95 byte för 19 spann jämfört med 57 byte i nuvarande system. En adaptiv gles lista är möjlig men skulle behöva en andra synlig kernel eller annan form av komprimering. Inte införd. |

Underlag: [Ataris Stella Programmer’s Guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), [projektets 30-trickregister](https://github.com/Odourman/WRONG-TRACK/blob/a53a4ce1d7441fc1467cbf3d10eede4747c0dc59/docs/RESEARCH_NOTES.md), [tidigare mätning av tät multiplexning](https://github.com/Odourman/WRONG-TRACK/blob/a53a4ce1d7441fc1467cbf3d10eede4747c0dc59/research/advanced-rendering-research-ii/README.md) och [tidigare mätning av kostnaden för exakta levande vagnbeskrivningar](https://github.com/Odourman/WRONG-TRACK/blob/a53a4ce1d7441fc1467cbf3d10eede4747c0dc59/research/advanced-rendering-research-ii/live-state/REPORT.md). Tidigare experiment från bland annat THE SKRAUN och THE CABIN användes som referens för rasterkvalificering och återanvändning av redan beräknade masker, inte som en garanti om tillgängliga visningsresurser.

## Regression och media

- Stella: 112 977 fulla 262-rasterrutor i fyra naturliga och fyra riktade controlleruppspelningar. Gopher2600: 99 980 fulla 262-rasterrutor i fyra naturliga uppspelningar. Inga nya rasteravvikelser i denna kandidat. Samma ROM i båda.
- Hela det skyddade spelintervallet $B9–$D8 matchade referensen byte för byte. Alla 426 200 skrivningar till TIA-ljudet matchade värde och absolut tid. 98 293 observerade positioner och renderingspekare i kontroll av den rättvisa lokväxlingen matchade exakt. 12 954 kvalificerande överlappningsrutor i Gopher delades 6 477/6 477.
- Högsta observerade stackdjup: 7 byte. Minsta först observerade RIOT INTIM vid VBLANK-väntan: 1, mot föregångarens lägsta 2 i samma kampanj. Overscan minst 2. Detta är mätt, inte ett absolut WCET-bevis för alla tänkbara kombinationer.
- Spelvideo: 182 s / 10 920 sammanhängande verkliga emulatorrutor, utan klipp, med emulerat TIA-ljud. Rå audio från hela videospelningen (31 440 Hz stereo) var byteidentisk med referensen. Lokens pixelmasker matchade i varje bildruta.
- Matchade närbilder visar den ursprungliga grova positionen, det nya mellanläget och samma slutposition. Ingen färgpalettändring och ingen avsiktlig åtgärd av den optiska färgblandningen.
