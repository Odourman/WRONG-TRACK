# WRONG TRACK! · GATE RAIL SPARSITY CORRECTION I

**Speltestkandidat. NTSC F6, 16 384 byte. Ingen merge, release eller fysisk hårdvaruverifiering.**

- ROM SHA-256: `64047943c2b807c69a9ffcca54a2fc283698011fce13f942a35c920e91e9d211`
- Fryst bas: FAST6, källcommit `19f4bf2f4c3c8f2081d35abc4d0bd9193256739f`, ROM SHA-256 `eac5a586c3c639fcf30c255533a4cb60cf41e761f496935882045aac6f834cf3`.
- FAST6 och alla tidigare varianter är oförändrade.

## Fel och korrigering

Vid yttre stängning lät tre jämna rasterrader i `GateOuter` PF1:s två lägsta bitar rita en extra åtta färgklockor bred remsa på det **öppna inre spåret**, speglad på båda sidor om stationen. De lagrade maskerna innehöll alltså både den avsedda yttre bomformen och en oavsiktlig bit av grannspåret.

Tre tabelldatabyte i bank 0 ändrades: `$F57E: $FB → $F8`, `$F580: $FB → $F8`, `$F582: $CB → $C8`. Inga andra ROM-byte ändrades. Inga nya instruktioner eller CPU-cykler, inga ändrade registerskrivningspunkter och ingen ändring av TIA Ball/PQ, bomlogik, vinnarfärg eller färgpalett. Ball-aktiveringsströmmarnas avlästa bitar är byte-verifierade mot FAST6. Alla fyra bomfaserna finns kvar.

## Verifiering

- I Gopher2600 spelades en naturlig hel fyrfassekvens upp på båda ROM-versionerna. Pixeldata visar endast 48 borttagna rälsfärgade pixlar per bild i yttre stängt läge, över exakt 51 bilder. TIA-färgen i återstående pixlar, geometrin och ljudspåret är oförändrade.
- I Stella jämfördes alla fyra faser i samma faktiska spelstatus i två scener, en med två lok och nio vagnar. Hela det öppna spårets remsor matchar respektive öppet läge exakt, vid både inre och yttre stängning. Bommarnas form, röda markering, station och vagnar är bildidentiska mot FAST6 utanför de borttagna rälsbitarna. Före/efter-PCM är identiskt. Bilderna visar emulatorns verkliga raster, med redovisad fasstyrning för likadana jämförelsescener.
- Fyra naturliga joystickrepriser, **99 980 mogna 262-radersbildrutor per emulator**, i både 1P och 2P. Spelstatus, bomfaser och **379 778 tidsatta TIA-ljudskrivningar** matchade FAST6. Alla övriga bildpunkter matchade i Stella; 5 374 bilder med yttre bom stängd hade bara den avsedda lokala pixeldifferensen (vissa rälsbitar var skymda av lok).
- Fem riktade återprov av tidigare timingfel gav 225/225 mogna ramar vid 262 rader per fall. Högsta observerade stack: 7 byte. Faktisk SMOKE_PASS med godkänd kedja och två byteidentiska DASM-byggen.
- Det tidigare miljontestet gäller fryst FAST6. Denna trebytesrevision har den riktade täckningen ovan, inte ett nytt miljontest eller godkännande av fysisk hårdvara.

Underlagen innehåller båda före/efter-bilderna, testskript, inmatningar, råloggar, komplett byggbar källa, ROM och SHA-256-manifest.

