# WRONG TRACK! | MAIN Rail Contact I | 2026-12-21

Speltest på användarens uppdrag. Ingen release, merge, acceptans eller oberoende verifiering.
Bas 285a0167855c05e9d0f1783ce007768f70dec371, research/frame-audit-remediation-i, SHA256 01f0b5a4ac998e131a842225a01490eb19dd135474272a8a90f84aaa77f51a7f. Ombyggd byteidentiskt från Drive 1c96-sXKmC6z1R1BchmzMYLdBYwjIyFeq.
Kandidat 604f4208e71207afc8c8a468af59dc9edba9ffbc024980b25a1db1ef6bd17419, NTSC F6 16384 byte. Bygg med DASM via bash build.sh output. Patchen appliceras med patch -p1 i basens katalog med src.

## Ändringar
67 respektive 21 byte ändrade i bank 0 och 1. Bank 2 och 3 identiska. Dörren öppnas ytterligare en fasadrand nedåt vid x76–83, bank 0 F66A FE till 7E. DOOR_ONLY isolerar denna enda byte.
Rälsens vågräta rader flyttas från 32/80/112/160 till 36/84/116/164. Lodräta sliprar fyra färgklockor in mot mitten på respektive planhalva. 20/44/112/136 är vänsterkanter. Ny gles rytm i hörn. Spelkoordinater, lok, vagnar och kollisionskod är kvar. Viss kontakt med kanten finns på lodräta lok och en fri vagn kan ha en sista ockrarand under rälslinjen. Visuell bedömning kvar vid kurvor, bommar och upphämtning.

Sista strecket använder tidigare blank y164. GRP0/1 och ENABL nollas, PF1 och PF2 skrivs senast c26. LDX LengthSum+3 ger 3. VBLANK c70 och WSYNC c76 enligt instruktionerna. CTRLPF återställs före HUD. AudioReturnTail återställer DF. Tidigare prov edge släckte c68 och klippte sista tre pixlar. v2 har två raders förskjutning, v4 endast två på botten. Dessa är jämförelseprov.

## Avgränsade kontroller
SMOKE_PASS med gemensamt kit och X11-hjälpskript via lokal Xorg dummy-adapter. Gopher2600 HEADLESS på riktiga ROM, debuggerstart via PC fdcd till fdd2 efter 40 respektive 67 steg. 1800 + 3600 ramavläsningar, samtliga 262 rader och identisk RAM-dump mot bas. I andra provet matchar även båda ljudkanalernas register för alla 3600 stickprov. Ingen PCM-jämförelse.
Stella 6.7.1 via X11. capfull avser spelbar ROM. Jämförelsebilderna använder två separata testkopior med gemensam seed via A9 2E vid DC2. 420 skärmsamplingar per kopia, 306 respektive 304 unika bilder när blå pixlar nollats. 48 gemensamma lägen, övriga omatchade. Bildparen väljs genom likhet utanför blått, är ingen fristående regressionskontroll. Överst 001/001, nederst 109/110. 160x240 från Stella-fönstrets 960x720 med närmaste granne. tests innehåller råloggar och hjälpskript från arbetsytan, körda med kit i kit/ och ursprungspaket i ev/.
Sex fulla band, maximal last, alla bomfall, heltäckande kontroll av raster och fysisk konsol återstår. Äldre rapporters kvalificering överförs inte.

## Video
WRONG_TRACK_RAIL_CONTACT_I.mp4, SHA256 6ea5625003cedf13a97fb53a832b21696090cf0fb53ca5c9a757f7f97802e656. 182 sekunder, 10920 utmatade bilder, Stella via X11, automatisk tangentsekvens med FIRE, riktningsbyten och möjliga omstarter. SDL disk fångade stereoljud F32. Ljudets längd anpassades till väggklockan med atempo 1.04701749 och 0,30 s starttrim. Synk är uppskattad. X11 kan upprepa eller missa bildrutor. Ingen individuell granskning av alla videorutor.
GitHub-patch 5d36c620a47f62a50dd29f52b882727d0cbfad04, blob 362408589f87d3d65379fe343a7952c3300fb82a. Drive https://drive.google.com/drive/folders/1c_q6wj5OSD8OTZCUii3V1J7wDRNoxKK-
