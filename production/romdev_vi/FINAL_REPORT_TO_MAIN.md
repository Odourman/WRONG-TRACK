# WRONG TRACK! — ROM DEVELOPMENT VI slutrapport till MAIN

Datum: 2026-12-02  
Status: teknisk produktionskandidat verifierad; produktgodkännande ej utfärdat. Ingen main-integration.

## Kandidat och identitet

- NTSC Atari 2600, exakt 16 384 byte, F6, fyra 4 KiB-banker, ingen extra cartridge-RAM.
- ROM SHA-256: `c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004`.
- Primär produktionsgren: [production/romdev-vi-rail-sprite-audio-20261202](https://github.com/Odourman/WRONG-TRACK/tree/production/romdev-vi-rail-sprite-audio-20261202), verifierad commit `083d571b14f5616c02f3074871fc0daa5cbe1b02`.
- ROM V-reserv SHA-256: `c57f06f4cf04e50fb306f54c1c241ac1acbb4ee788f2ddd59b4cac3f8398be72`.
- Native DASM-build och hashkontroll: PASS.

## Verifieringsresultat

Primär [GitHub Actions-körning 46987661239](https://github.com/Odourman/WRONG-TRACK/actions/runs/46987661239): SUCCESS på exakt primär commit.

- ROM V/VI-paritet: 2 000 aktiva rutor; identisk joysticksekvens, relevanta speltillstånd och bitidentiskt TIA-ljud. Kandidaten hade 0 pixel-, clipping- och HUD-fel.
- Oberoende RGB-kartkontroll: 2 189 råbilder, 0 aktiva kartfel och minst 158 rälsbildpunkter.
- Agenterna nybörjare, försiktig, aggressiv, expert, strategisk, slumpmässig och adversarial hade sju unika joystickhashar. Alla hade 0 tekniska invariantfel. Den slumpmässiga profilen fick ingen leverans och en kollision under sitt korta 1 200-rutors prov.
- 100 000 aktiva stressrutor verifierades. Samtliga 100 099 totala rutor hade 262 scanlines. Stress nådde nivå 4 med 76 nivåövergångar, 255 leveranser, 100 kollisioner varav 70 vagnträffar. Rörelse-, spår-, kollisions-, HUD-, poäng-, pickup- och pixelavvikelser var 0.
- Kontrollerat longplay: 20 000 aktiva rutor, 20 088 bildrutor och 334,8 sekunder vid 60 Hz. Nivå 1–9 nåddes, spel fortsatte efter nivå 9, 0 Game Overs, 77 leveranser, TIA-ljud och 0 spriteklipp.
- Negativkontroller fångade ROM V:s gamla lokklippning, ROM III:s felaktiga synliga bana och ROM IV:s HUD-/spriteöverlapp.
- ROM VI:s minsta rapporterade overscan-timer var 4 (P5a rapporterade 5). Min SP var 251, motsvarande 4 observerade bytes stackdjup från SP=$FF. Alla raster- och TIA-gränskontroller passerade utan överrun.

## IV/V/VI-jämförelse

Separat evidenskampanj, utan spelkod- eller ROM-ändring:
[GitHub Actions-körning 46991200821](https://github.com/Odourman/WRONG-TRACK/actions/runs/46991200821), SUCCESS.

Branch: [production/romdev-vi-media-comparison-20261202](https://github.com/Odourman/WRONG-TRACK/tree/production/romdev-vi-media-comparison-20261202), commit `53c8cf07642d12113fab88717d503a620c9ba720`.

Körningen skapade en märkt trevägsfilm från faktiska Gopher2600-bildrutor för ROM IV, V och VI, VI-TIA-ljud, granskningsbild och rå JSON/CSV. ROM V och VI använde samma joystickhash `255e3be3e8049505dc64f16b44e141dcaa51661700c6a306e25661234555f445`; IV-spåret divergerade som väntat under det kända felaktiga ROM IV-spelet.

## Paket

Primärt evidenspaket (97 873 019 byte):  
[ROMDEV-VI-FINAL-EVIDENCE](https://github.com/Odourman/WRONG-TRACK/actions/runs/46987661239/artifacts/15662833471)  
ZIP SHA-256: `92de3a82c297828f505302785017eb0349a032e9d30c95730a343831aa7e90b9`

IV/V/VI-jämförelsepaket (3 864 079 byte):  
[ROMDEV-VI-IV-V-VI-COMPARISON](https://github.com/Odourman/WRONG-TRACK/actions/runs/46991200821/artifacts/15665272432)  
ZIP SHA-256: `e41c507a715d32693cc7f564d12285966cd42be608ec6ff6ffb19b16292657d3`

Artifacts har 90 dagars retention till 2027-03-02. ROM och full källkod finns i GitHub-grenarna. Det kompletta primärpaketet innehåller ROM, källkod, longplay med ljud, TIA-ljud, PNG-bilder, bildrutehashar, rådata och tester.

## Kvarstående begränsningar

1. Den primära arbetsmiljön kopplades från efter att Actions slutförts. Därför kunde jag inte själv öppna PNG-/videofilerna eller visuellt granska varje bildruta. Full RGB-bildruteaudit och representativa bilder finns i primärartefakten; maskinverifiering ersätter inte subjektiv mänsklig visuell granskning. MAIN och oberoende VERIFICATION behöver göra den slutliga visuella bedömningen.
2. Drive-mappen finns: [WRONG TRACK ROM DEVELOPMENT VI EVIDENCE](https://drive.google.com/drive/folders/1rcyq5p0wBk9-DByoxwn2_N0EPN-W7r-f). ZIP-uppladdningen misslyckades eftersom Drive-uppladdningsverktyget kräver lokal arbetsmiljö och svarade `no primary turn environment is available`. Därför finns ROM/video/evidens i GitHub-artifakterna, inte i Drive-mappen.
3. ROM V-grafiken är bevarad som reserv och ROM VI är inte integrerad till `main`.

## Beslut

ROM VI är en tekniskt verifierad produktionskandidat. Produktgodkännande och visuell acceptans tillhör MAIN och oberoende VERIFICATION; inget sådant godkännande påstås här.
