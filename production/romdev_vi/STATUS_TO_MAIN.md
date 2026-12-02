# ROM DEVELOPMENT VI — status till MAIN

Status för kandidat SHA-256 `c1ae765c7845de9ca49aa15e2055ec4792e2c6890c772ba27282de52cd21a004`:

| Krav | Status |
|---|---|
| NTSC, 16 384 byte, F6, ingen cart-RAM | PASS, native DASM / Actions |
| ROM V-kandidatparitet | PASS, 2 000 aktiva rutor, samma inputhash och bitidentiskt TIA-ljud |
| Synlig spelkarta och aktiv HUD | PASS för VI; ROM III och ROM IV negativa kontroller upptäcktes |
| Lok och spriteklippning | PASS för VI; ROM V negativkontroll fångades |
| Sju profiler, unika sekvenser | PASS, alla olika joystickhashar |
| 100 000 aktiv stress | PASS, 100 099 totala rutor med 262 scanlines; 0 tekniska invariantfel |
| Nivå 1–9 och fortsättning efter nivå 9 | PASS i 334,8 sekunders försiktigt longplay; 0 Game Overs |
| Ljud och bilder | PASS tekniskt; WAV/TIA-data, videor, PNG och rå bildruteaudit finns i primärartefakten |
| IV/V/VI-jämförelse | PASS i separat Actions-kampanj; faktisk märkt video skapad |
| Visuell mänsklig slutgranskning | Återstår: arbetsmiljön kopplades från, så jag kunde inte öppna bild-/videofilerna själv |
| Google Drive ZIP-uppladdning | Återstår: kräver lokal arbetsmiljö, som blev otillgänglig. GitHub-artifakterna finns kvar i 90 dagar |
| Produktgodkännande | Ej utfärdat; tillhör MAIN och oberoende VERIFICATION |

Se [FINAL_REPORT_TO_MAIN.md](FINAL_REPORT_TO_MAIN.md) för SHA-256, testvärden och alla länkar.
