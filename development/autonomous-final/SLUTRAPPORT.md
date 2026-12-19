# WRONG TRACK! | NTSC F6 speltestkandidat

**ROM SHA-256:** 33c01ab0a6fc1f844ce962561971336f208a05c73918308e6c2e1489a72d219d
**Exakt verifierad GitHub-källversion:** af56ac1adfe899ccad177437440a612cc7c9fcb3
**Format:** NTSC, 16 384 byte, fyra F6-banker om 4 KiB, 128 byte RIOT-RAM, ingen kassett-RAM eller specialchip.

## Spel och ändringar

Spelbar helhet från titel till slutresultat. SELECT växlar 1 PLAYER / 2 PLAYERS, FIRE startar, och en ny FIRE-tryckning från resultatet går tillbaka till titelskärmen. Inbyggd datorförare i 1P. Slutskärmen visar vinnare eller oavgjort samt båda poängen. Aktiva matcher kan startas om med RESET utan att spelläget ofrivilligt växlar. TIA-ljuden för start och lyckad bomstängning har fått egna signaler. Den befintliga spelplanen och lokens visuella identitet är kvar.

Två ursprungliga sällsynta fas 0/16-överskridanden reproducerades i båda emulatorerna. I integrerade kandidaten är behörighetskontroll och återplacering av upptagna godsvagnar fördelade över två lugnare overscanfaser. En upptagen vagn visas inte en gång till under väntan. Högst två mellanliggande bilder utan ersättningsvagn är avsiktligt. Möjliga ersättningsplatser beräknas för det nya tågläget. Det ändrar den exakta ordningen för en del slumputfall mot den äldre ROM:en, inte farten, kollisionerna, kvarvarande liv eller utdelningen för levererat gods. Tidslasterna 44/37 höjdes inte och rastergränsen ändrades inte. Försök med tidigare placering av hela arbetsmängden i VBLANK och färgomläggning som spillde pixlar förkastades.

## Verifierat på exakt ROM

- Två rena native DASM-byggen byteidentiska. Ny faktisk SMOKE_PASS med delad godkänd Atari-toolchain.
- Stella: **2 000 000 aktiva bildrutor**, 1 000 000 per spelläge, åtta separata controller-only-lanor. 2 044 957 bildrutor totalt före avdrag för fem inledande bildrutor per process. Alla 2 044 917 mogna bildrutor var 262 rasterrader. Inga observerade raster-, callback- eller RAM-guardfel. 417 fullbordade matcher, 8 696 poängförändringar och 18 777 aktiva bildrutor där båda tågen hade tre vagnar.
- Riktade prov i både Stella och Gopher2600 täckte start, hållen SELECT, FIRE-kant, modespecifik omstart, naturligt slutresultat, vunnen match och oavgjort samt kretsen tillbaka till titelskärmen. Stock Stella körde den nya titeln och gick in i tvåspelarläge med riktiga kontroller.
- Två inledande Gopher-busspår på exakt kandidat: 6 852 mogna bildrutor, 262 rader i alla, faktisk maxstack 7 byte, inga guardfel och endast avsedda F6-växlingar. Lägsta observerade INTIM vid de första vänteläsningarna i detta urval: sju i VBLANK och två i overscan. Detta är mätt stickprovsmarginal, inte ett universellt WCET-bevis.
- Autentiska native Stella-videor i 60 bildrutor/s visar hela riktiga matcher med TIA-ljud: ensamspel cirka 60 sekunder och tvåspel cirka 68 sekunder. Båda använder exakt kandidat-SHA.
- Tre separata passiva Stella-prov om 50 000 bilder vardera, på titeln, i 1P och i 2P. Inga raster- eller guardfel efter start. Titeln startade aldrig av sig själv. I 1P avslutade den datorstyrda motståndaren den naturligt påbörjade matchen; stilla styrning i 2P innebär att de självdrivande loken fortfarande kan cirkulera utan att matchen framtvingat tar slut.

## Spelbalans och kvarstående begränsningar

I slutkandidatens 241 agentmatcher i 1P vann den spelande testsidan 74, datorn 149 och 18 slutade lika. Den enkla slumpstyrningen tog 5 av 69; den lokala ruttplaneraren tog 34 av 74, med 33 förluster och 7 lika. De 176 agentmatcherna i 2P gav 72 segrar på vänster sida, 89 på höger och 15 lika. Median: 55,2 s i 1P och 70,5 s i 2P över dessa artificiella strategier. Detta är inte mänskliga vinstsannolikheter eller bevis för perfekt sidadelning. Testerna använder flera agentpolicyer, och spelarportarna växlas mellan matcher när två agenter jämförs.

Den hårdvarumässigt säkrare ursprungliga rail-/godsgrafiken valdes framför de nya färgvarianter som visade kontur- eller rasterfel. De mer ambitiösa alternerande bommarna är inte integrerade. Ingen universell cykelgräns, ingen fysisk körning på omodifierad Atari 2600 eller RetroN 77 och ingen separat oberoende slutverifiering hävdas. Kandidaten är fryst för provspelning, inte en officiell release. Golv för mänskligt speltest: prova titel/RESET och en full match i båda lägena, kontrollera läsbarheten hos gods och bommar på den riktiga skärmen och notera vad som händer när båda spelar defensivt.


## Kompletterande Gopher2600-långprov på exakt SHA

Två inspelade styrsekvenser från Stella utan tillståndsinjektion spelades om i ett separat Gopher2600-körspår: **48 505 aktiva bildrutor** (24 052 1P och 24 453 2P), och **49 990 mogna bildrutor** totalt. Samtliga mogna bilder hade 262 rasterrader; inga RAM-guardavvikelser; största observerade stack 7 byte; endast kontrollerade F6-hotspotväxlingar. Lägsta registrerade första INTIM-läsningar i de instrumenterade väntedragningarna var 8 i VBLANK och 2 i overscan. Detta är inte ett universellt WCET-bevis.

Slutstatus: bygg och utvecklarkvalificering klar; separat oberoende granskning, mänskligt speltest och fysisk hårdvarukvalificering återstår. Repoets tidigare main och historiska kandidater ligger kvar oförändrade.

Ett längre kompletterande Gopher2600-prov på samma frysta ROM pågår. Det ingår inte i de verifierade räknarna ovan och betecknas inte PASS förrän det faktiskt är klart.
