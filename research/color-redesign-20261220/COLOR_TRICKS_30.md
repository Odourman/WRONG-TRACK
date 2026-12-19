# WRONG TRACK! — 30 tekniker tillämpade på den nya paletten

Utgå från projektets tidigare verifierade WHITE TALL och WHITE STABLE och den äldre färgforskningen FR1-W/Overlay. Fullständig ursprunglig lista: LET ME OUT_30_URSPRUNGLIGA_ATARI_TRICK_HISTORISK_2026-11-16 (Drive). Katalogen bedömer var och en; uppmätt native-status gäller konkreta ROM-försök, inte [externt dokumenterade exempel](https://www.atariage.com/2600/programming/2600_101/docs/stella.html).

| # | Teknik | Nytt i färguppdraget |
|---:|---|---|
| 01 | Sprite multiplexing | Samma Y kan innehålla båda lok och flera vagnar. Ingen vagn ska få låna ett helt lok. En separat lastmarkör behöver PF-fallback. |
| 02 | Mid-scanline GRP rewriting | Kandidat för extra form, inte ett självständigt tredje färgregister. Förlorad lokpixel är underkänt. |
| 03 | Venetian blinds | Varannan rad separerar redan blå räls och ockra gods. Bevara integriteten hos TALL:s tre aktiva rader. |
| 04 | Sprite flickering | Tidigare native pulser mättes på samma vita/cyan-fas. Den nya paletten utnyttjar full frekvens; börja inte blinka bort gods för att färga bommen. |
| 05 | Dynamic playfield sprites | Gemensamt PF innehåller alla nio vagnar. Spännen ska skydda ockrafärgen där kopplad vagn korsar bom. |
| 06 | Mid-frame sprite resizing | NUSIZ kan göra en missile till bomarm, men delar storleksregister med lok. Inte värt en skyddad förändring utan deadline- och färgbevis. |
| 07 | Asymmetric playfield | Blått even, ockra odd; avgör om separata delzoner kan bevaras utan tidig/höger PF-skrivning. Parat pixeltest krävs. |
| 08 | Two-line kernel | Nyckeln: blå räls och ockra vagnar på sammanflätade rader, fasta bomzoner och en särskild udda armrad. |
| 09 | VDEL / Delayed Graphics | Förskjutning av masktid kan hjälpa i en spriteskiss men tillför ingen färgkanal. Använd inte till den 60-Hz-lösning som redan kan hålla lokbilderna intakta. |
| 10 | HMOVE Fine Positioning | Vid bom som sprite måste vänster/högerläge och kantartefakter bevisas. Den enklare delade PF-lösningen slipper ingrepp. |
| 11 | Late HMOVE | Inte vald: ger inget oberoende färgregister och tillför variantberoende risk. |
| 12 | Raster Color Changes | Faktiskt native: fast blå/ockra, gemensam zon, tvådelszon, rött endast stängt, villkorad återgång till ockra vid gods. |
| 13 | 48-Pixel Score Kernel | Behåller start-/slutskärmar; spelarägarskap på aktiva scorefält får samma färg som sitt lok. Testa bevarad geometri och logik. |
| 14 | Multiple Display Kernels | Bevara den nu mätta bandväxlingen vid bom. Pröva färgval i VBLANK snarare än dyr extra villkorsgren på varje synlig gate-rad. |
| 15 | NUSIZ Sprite Duplication | Två symmetriska bomkomponenter kan ha känd X-separation, men båda loken behöver bibehålla exakt NUSIZ. Inte en allmän lösning på variabelt gods. |
| 16 | Sprite Reflection | Bevara lokens spegelvändning och använd inte REFP som bompositionering; ingen färgnytta. |
| 17 | Missile / Ball Reuse | M0/M1 är rödorange/turkosa via lok, boll har PF-färg. En ny palett gör P0 möjlig som orange signal men inte som separat riktig röd. |
| 18 | Playfield Score Mode | Relevant för spelarnas score/liv, men olämpligt på banan: två PF-halvor skulle låna orange/turkos och därmed tappa den gemensamma blå rälsen/ockran. |
| 19 | Playfield Priority Switching | Kan gömma vagnar bakom bommen och missleda om lastens position. Bevara etablerad prioritet. |
| 20 | Hardware Collision Latches | En möjlig passiv överlappsmätning, inte ersättning för de deterministiska logiska växlarna, kollisionerna eller ägarreglerna. |
| 21 | RIOT Timer Scheduling | Mäta ny VBLANK-marginal från palett- och bomvalet; inga längre timers eller rasterdispenser. |
| 22 | Stack / RAM Mirroring | Använd E0/EE i dokumenterade renderingsfaser för bomfärg. Ingen utökad stack/RAM. Tänk på att scorefält återanvänder EE. |
| 23 | Undocumented 6502 Opcodes | Behövs inte. Ingen portabilitetsrisk utan konkret native vinst. |
| 24 | Precomputed Tables and Cycle-Exact Kernels | Mät faktisk palett, förberäkna alternativ och jämför semantiskt tillåtna pixelmasker; optimera mer sällan i VBLANK om aktiva deadlines är trånga. |
| 25 | Stack-Based TIA Register Tricks | Inte vald. Låg visuell nytta här jämfört med fastrad, hög risk att förstöra stackgräns. |
| 26 | Timing-Based Horizontal Scrolling | Statisk spelvärld. Ändrar inte tilldelningen av färgkanaler; irrelevant för godsets läge. |
| 27 | SCABS | Uteslutet av standard F6. |
| 28 | Superchip, Supercharger, extra RAM | Uteslutet av 128-byte-kontraktet. |
| 29 | DPC | Uteslutet; extra kassetthårdvara ändrar inte TIA:s färgägarskap. |
| 30 | DPC+, CDF, ARM | Uteslutet; ny mapper/profil är inte tillåten. |

### Korsreferenser
- WHITE TALL:s nativekärna och positiva maxlastprov, FR1-W:s segregerade bomzon samt äldre rena dispatch-fel finns på [WRONG TRACK! Issue #2](https://github.com/Odourman/WRONG-TRACK/issues/2). Ny palett ändrar hur mycket överlapp som syns, inte TIA:s resurser.
- [THE SKRAUN:s upright-studie](https://github.com/Odourman/the-skraun/blob/main/docs/MAIN_II_RESEARCH_30_ATARI_TRICKS_SKRAUN_UPRIGHT_IDENTITY_OPTIONS_2026-11-16.md): en enfärgad missile kan ge en kolumn men delar färg med sin spelare; inte direkt överförbar till två röda bommar.
- THE CABIN:s grafiklabb och RIOT-återvinning samt FISH SLUICE:s HUD-kvalificering visar varför RAM-livstider och timerålder mäts separat från en grafisk jämförelse. MELLANRUM:s kvalificerade rendererarbete visar skillnaden mellan matchade visuella signaler och ny fysisk hårdvarukvalificering.
- [Steven Huggs treströmskernel](https://8bitworkshop.com/docs/posts/2025/versatile-three-stream-kernel.html): ta med abstraktionen för beräknad displaylista och tydliga deadlines, inte ett generiskt extra RAM-krävande färglager.
- Den [officiella Stella-palettkällan för 6.7.1](https://github.com/stella-emu/stella/blob/6.7.1/src/common/PaletteHandler.cxx) är referens; levererade värden är i stället samplingar av faktiskt observerade RGB-pixlar från en native palettramp.
