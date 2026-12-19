# WRONG TRACK! – tydligare godsvagnar

**Rekommendation: WHITE TALL, vitt gods med något högre fria vagnar.** Vitt syns mot den gulbruna rälsen och bredvid de gula och blå loken. Ingen avsiktlig blinkning. Bara de fria vagnarna förlängs, från fyra till sex rasterrader i sin renderingszon. Eftersom godset ritas på varannan rad betyder det tre aktiva rader i stället för två. Kopplade vagnar behåller sin form och sitt läge bakom respektive lok. Detta är en speltestkandidat, inte en officiell release.

| Spelbart alternativ | TIA | ROM SHA-256 | Källcommit |
|---|---|---|---|
| WHITE TALL, rekommenderad | $0E | e1ddc1c6eb9a25441afc23f7a64fc4d74da904f6255628bfa8d7753ff1e206d6 | [efd113f](https://github.com/Odourman/WRONG-TRACK/tree/efd113ff6fb204cb1bcee120da59f7494f4780e9) |
| WHITE STABLE, originalhöjd | $0E | 3085932308447185c96ae8a19e266bfe08fd401cbabe8b92e5c970b196d3b507 | [2486cb1](https://github.com/Odourman/WRONG-TRACK/tree/2486cb19043c7705018344ae4d609b15c38e163c) |
| CYAN STABLE, originalhöjd | $AE | 2ed4cff2693703afbf343125a549c42692916894f2befd0959193e9bf3d7140c | [0fe2320](https://github.com/Odourman/WRONG-TRACK/tree/0fe23207398b94abcaccab53ea9a95b1b24379cc) |

NTSC F6, 16 384 byte, fyra banker om 4 KiB, 128 byte RIOT-RAM. Frysta G är oförändrad: 33c01ab0a6fc1f844ce962561971336f208a05c73918308e6c2e1489a72d219d. Ingen merge eller release.

## Färg, form och flimmer

Vitt, cyan, orange, magenta och gult byggdes och spelades upp på samma styrsekvens. I Stellas standardpalett var vit 2,09:1 mot rälsens relativa digitala luminans, cyan 1,62:1, orange 1,43:1 och magenta 0,99:1. Gult var ljust men använde exakt samma TIA-kod som P1. Dessa är kontrastmätningar av verkliga emulatorpixlar, inte värden för fysisk CRT eller ett mänskligt upptäckbarhetstest. I 495 mogna native Gopher-bilder ändrades de avsedda färgerna utan att någon färgad pixel ändrade silhuett i de likhöga alternativen; matchade spel-RAM och ljudregister var identiska.

Fasta band kring bommarna bibehåller den gamla gulbruna färgen och geometrin. Fem varianter byggde vidare på asymmetrisk PF och en tvålinjerskernel med separat bomzon. Titelslingan flyttades till ledigt ROM i bank 3; första synliga titelbyten behöll sin ursprungliga klocka, vilket undanröjde en uppmätt 21-pixelsavvikelse i ett tidigare försök. Delad TIA-färg gör att godset närmast bommen i den zonen kan förbli gulbrunt vissa rader. Lok, räls, orientering och spelarägarskap byter inte färg. Ingen ändring av kollisioner, RNG, poäng, kontroller, start- eller slutbeteende.

Höjderna 4, 6 och 8 testades. Både spannens start/slut och målarens höjd måste stämma. Ett isolerat höjdbyte utan tabeller gav falska lodräta streck och förkastades. Det korrigerade H6-försöket lade till 21 186 vita native pixlar jämfört med WHITE STABLE i 1 000 återspelade bildrutor, utan att en enda lokpixel ändrades. H8 lade till 38 738 men gav de fria samma höjd som de kopplade. Inga logiska upphämtningspositioner ändrades.

Separata pulsförsök varierade två cyanljusstyrkor men bibehöll grovkonturen kontinuerligt. Uppmätt i 359 aktiva bilder: 60,00/31,75/21,06/17,55 ljuspulser per sekund vid 60 bildrutor/s. Största mellanrum 1/2/3/4 bildrutor. 17-fascykelns gräns innebär att de långsammare inte har exakt 30/20/15 Hz. Ingen variant släckte godsvagnen. Fast vitt är tydligt redan i första bildrutan och undviker pulsering.

## Native kvalificering och resurser

- Godkänd gemensam toolchain: ny faktisk SMOKE_PASS. Två rena, byteidentiska DASM-byggen per levererat alternativ från exakt publicerad GitHub-källa.
- Gopher2600: två öppet reproducerbara 25 000-bildrutors styrband per alternativ i båda lägen. 49 990 mogna bildrutor, varav 48 505 aktiva, inga andra mogna raster än 262 och inga RAM-guardavvikelser. Tolv avslut per variant. Endast kontrollerade F6-hotspotväxlingar, observerad stack högst 7 byte.
- I det matchade 1P-bandet: 31 naturliga bildrutor med två aktiva lok, fulla 3+3 kopplade vagnar och tre fria som inte inväntade ersättning. Spelrelaterat RAM matchade frysta G bildruta för bildruta i de långa spåren, liksom 216 070 ljudregisterskrivningar inklusive observerad bild-, rad- och färgklocka per alternativ. White Tall ändrar förväntade renderingsbuffertar.
- Stella: nio riktade controller-only-prover per levererat alternativ, 26 571 mogna bildrutor, noll raster- eller RAM-guardfel och noll differenser i jämförda spelvärden mot G. Inkluderar titel, SELECT, FIRE, aktiv RESET och resultat/återstart. Spelvideor använder riktig Stella-rendering och kärnans faktiska tvåkanaliga TIA-ljud från samma styrband.
- Extra Stella-liga: WHITE TALL och WHITE STABLE vardera 200 000 aktiva bildrutor, 100 000 i vartdera läget. 53 avslut per variant, inga observerade raster-/guardfel och byteidentiska controller-, match- och samplingsloggar mellan formerna. Stackvärdet 7 kommer från Gopher, inte från den snabba Stella-ligan.
- Ingen extra permanent RAM eller stack. WHITE STABLE och CYAN STABLE ändrar 669/0/0/239 byte per bank. WHITE TALL ändrar 669/0/0/459 inklusive höjdtabeller. Per-radsmätning under maxprovet gav senast observerade WSYNC vid färgklocka 154 i det redovisade brädområdet (synlig origin), mot 145 i G; 3 CPU-cykler senare. Vid radens sista färgklocka 159 kvarstår 5 färgklockor i just detta vittne. Tidigaste INTIM-mätning i proven är 8 steg kvar i VBLANK och 2 i overscan. Timervärden och budgetar är oförändrade. Mätt stickprov, inte formellt fullständigt WCET-bevis.
- TRICKS_30.md redovisar alla 30. FR1-W, Overlay I och tidigare negativa dispatchprov lästes om. Fler färgskrivningar utan delad kernel gav 267–334 rader och omdirigering rad för rad gav 265/267. Ny bank- och bandindelning klarade 262. M0/M1 och bollen är tekniska alternativ men har delade färger, begränsad placering eller tidigare uppmätta dispatchproblem. Ingen generell omöjlighet påstås.

**Kvarstår:** oberoende granskning, fysisk Atari/RetroN 77 och mänskligt speltest. Prova främst bom och växel för att avgöra om den längre markeringen känns bättre på din skärm. Använd WHITE STABLE för en direkt A/B om den högre formen känns för stor.

Källor: [WRONG TRACK! FR1](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7756025513), [Overlay I](https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717583614), [Stella Programmer’s Guide](https://www.atariage.com/2600/programming/2600_101/docs/stella.html), [Huggs dokumenterade treströmskernel](https://8bitworkshop.com/docs/posts/2025/versatile-three-stream-kernel.html). Inga externa byggresultat överfördes till denna verifiering.
