# WRONG TRACK! – 48 individuella problem-ID:n, oberoende B5-verifiering

Exakt B5, SHA-256 `781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48`. Klassificering avser denna verifiering; ingen produktacceptans. En primär kategori per ID. Delvis löst kan innefatta kvarvarande mänskligt/fysiskt prov.

## Summering

- Acceptabel hårdvarubegränsning: 3
- Delvis löst: 20
- Kräver fysisk hårdvaruverifiering: 3
- Kräver mänskligt test: 10
- Oberoende tekniskt verifierad: 7
- Olöst: 2
- Valfri designförbättring: 3

| ID | Problem enligt MAIN | Tidigare konvergensstatus | Oberoende B5-klassificering | Evidens | Kvarvarande acceptans |
|---|---|---|---|---|---|
| G01 | Hela rälsrader färgsätts trots att signalen endast avser en specifik plats. | B1 CI-delverifierad | Delvis löst | COLUPF-puls i lokal signalkernel; statisk tabell och faktiska TIA-skrivfönster, raster PASS. | Lokal färg förbättrad; fortsatt färgberoende. Mänskligt och fysiskt läsprov. |
| G02 | Andra och tredje godsvagnen har förenklade silhuetter. | B5 CI-delverifierad | Delvis löst | Fullastat tåg, NUSIZ och två missilebredder; spriteorakel utan förlust i kampanjen. | Individuella silhuetter inte kompletta; bevara tillförlitlig rendering. |
| G03 | Rälsen och kurvorna är kantiga. | B5 CI-delverifierad | Acceptabel hårdvarubegränsning | Ny enkelrälsbank: 193/193 celler och 196 länkar, äldre bank använder dubbelräls. | 4 color clocks per PF-cell; mjukare kurvor kräver annan teknik. Äldre bankens hela visuella korridor ej formellt bevisad. |
| G04 | Växlarna skulle kunna vara tydligare. | B5 CI-delverifierad | Delvis löst | Alla 12 växelalternativ över kampanjen; bildanalys och markörer. | Läsbarhet för människor och vald riktning kvar. |
| G05 | Stationerna är inte tillräckligt självförklarande. | B5 CI-delverifierad | Delvis löst | Båda stationernas noder, leveranser och bildceller verifierade. | Symbolernas betydelse ska testas utan instruktion. |
| G06 | Godsmarkeringarna är abstrakta. | B5 CI-delverifierad | Delvis löst | Godspositioner 56/89/8b, pickup och formkodade markörceller; last 0–3. | Igenkänning av godsmarkörer behöver mänskligt prov. |
| G07 | Lokets grafik vid vertikal rörelse är förenklad. | B1 CI-delverifierad | Delvis löst | Vertikal mask i P0; positions- och pixelkontroller utan fel. | Visuell igenkänning som lok behöver mänskligt prov. |
| G08 | Explosionens sista fas liknar violett energi snarare än rök. | B1 CI-delverifierad | Delvis löst | Alla 24 faser och kraschpositioner verifierade; representativa videorutor granskade. | Sen grå avtoning är diskret; perceptuell röktolkning ej bevisad. |
| G09 | Vissa färger kan vara svåra att skilja åt vid nedsatt färgseende. | Delvis | Kräver mänskligt test | Färgkombinationer och formkodning observerade; lokal signal fortsatt färgberoende. | Testa färgseendevariation och riktiga skärmar; ej godkänd tillgänglighet. |
| G10 | Begränsad visuell miljövariation. | B5 CI-delverifierad | Delvis löst | Två strategiskt olika kartor, all-level replay, bank0 omväg; ingen tredje karta. | Mänsklig upplevelse av variation återstår. |
| B01 | En försiktig strategi kan nå nivå 9 utan kollisioner. | B1 Q4 CI, produktregel öppen | Oberoende tekniskt verifierad | Cautious 12 500 aktiva frames, 42 säkra leveranser, noll krascher, L9 och L9-reset. | Riskfri väg är avsiktligt tillåten; utvärdera om den är engagerande. |
| B02 | Spelet blir förutsägbart när spelaren lär sig bommönstren. | Delvis | Kräver mänskligt test | Periodiskt bommönster exakt enligt modell; växel och bom observerade. | Förutsägbarhet och upplevd utmaning måste bedömas mänskligt. |
| B03 | Endast två unika spårtopologier. | B5 CI-delverifierad | Delvis löst | Bank0 säker retur 3→7 noder, 68/66 nåbara noder per karta; båda bankerna valda naturligt. | Två kartor finns kvar; tredje karta endast separat designbeslut. |
| B04 | Begränsad ytterligare utmaning efter nivå 9. | Öppen | Valfri designförbättring | L9-tak och fortsatt progression/reset verifierade. | Utökad svårighetskurva kräver MAIN-beslut och mänskligt prov. |
| B05 | Nivåprogressionen premierar inte större laster i G1T. | B1 CI-delverifierad | Oberoende tekniskt verifierad | Q4: L1–2 en kredit, L3–9 lastkrediter; 1404 injicerade leveransfall PASS. | Teknisk Q4-implementering godkänd, inte produktbalans. G1T-regel ej ändrad. |
| B06 | Skickliga spelare kan nå poängtaket relativt snabbt. | Öppen | Delvis löst | 9999-mättnad och BEST verifierade i riktade fall. | Tid till tak för mänskliga experter ej verifierad. |
| B07 | Risk- och belöningsförhållandet är inte mänskligt kvalificerat. | Öppen, modellerad | Kräver mänskligt test | 144 oberoende modellerade körningar, sex nya seeds; B5 novice 3/6 till L9. | Ingen mänsklig balans eller final Q4-acceptans. |
| B08 | Begränsad variation i godsplaceringen. | Delvis | Delvis löst | Alla tre pickup-noder nåbara och faktiskt observerade. | Placeringarna är fortsatt fasta; variation är designfråga. |
| B09 | Avsaknad av alternativa hinder och bonusföremål. | Accepterad begränsning tills motiverat | Valfri designförbättring | Inga nya hinder/bonusobjekt i B5. | Kräver separat designbeslut och regression. |
| B10 | Långsiktig spelglädje och omspelningsvärde är inte bevisade. | Öppen | Kräver mänskligt test | Automatiserade modeller och emulatorreplay, inte mänsklig långtidsupplevelse. | Mänskligt långtidsprov och frivilliga omspelningar. |
| U01 | Titelskärmen förklarar inte hela risk- och belöningsmekaniken. | Öppen | Delvis löst | Titel, FIRE-start och skärmbyte verifierade; instruktionerna är begränsade. | Risk/kvot bör förklaras utan ökad texttäthet, efter användartest. |
| U02 | Skillnaden mellan säker leverans och riskleverans är inte självklar för en ny spelare. | Delvis | Kräver mänskligt test | Båda leveransvägarna, poäng, last och återkoppling verifierade tekniskt. | Nybörjare måste kunna tolka risk utan muntlig hjälp. |
| U03 | Signalernas betydelse bygger till stor del på färg. | Delvis | Delvis löst | Lokal COLUPF-puls och statisk formkodning; båda kartornas bildceller testade. | Dynamisk signalbetydelse är fortsatt färgberoende. |
| U04 | Det är inte tillräckligt tydligt vilken väg som är vald. | Öppen | Olöst | Ingen verifierad fullständig dynamisk vald-rutt-indikator. | Kräver separat design och timingkvalificering. |
| U05 | Det saknas tydlig information om hur nära spelaren är nästa nivå. | B5 CI-delverifierad | Oberoende tekniskt verifierad | B4 360 HUD-fel, B5 noll; 24 extra start/RESET-negativfel B4; B5 15140/15140. | LVL n:r och initialisering tekniskt verifierade; mänsklig begriplighet öppen. |
| U06 | Liv- och lastindikatorerna saknar självförklarande symboler. | Delvis | Delvis löst | Pip-masker/HUD-värden kontrollerade i kampanjerna. | Självförklarande symboler och titelförklaring ej mänskligt kvalificerade. |
| U07 | Begränsad information om varför en kollision inträffade. | Delvis | Delvis löst | Kollisionsklass, plats och 24-fasers explosion kontrollerade. | Om spelaren förstår orsaken kräver användartest. |
| U08 | G1T:s nya titelskärm är relativt texttät. | Öppen | Kräver mänskligt test | Faktisk titelskärm granskad; texttäthet observerad. | Lästid och begriplighet hos nybörjare måste mätas. |
| L01 | Motorljudet kan upplevas som monotont. | B5 CI-delverifierad | Delvis löst | AUDF0 fasberoende, volymkontroller, faktisk PCM och AAC analyserade. | Om variationen förbättrar motorljudet kräver lyssningsprov. |
| L02 | Ljudets subjektiva kvalitet är inte fullständigt bedömd. | Öppen | Kräver mänskligt test | 297416 registervärdeskontroller utan fel, två fulla PCM/AAC-analyser. | Ingen subjektiv ljudkvalitetsacceptans. |
| L03 | Begränsad musikalisk återkoppling vid nivåövergångar. | B5 CI-delverifierad | Oberoende tekniskt verifierad | Sfx6 och nivåövergångar kontrollerade i modell, emulator och registeraudit. | Musikalisk kvalitet och fysisk TIA ej bedömda. |
| L04 | Ingen särskilt kvalificerad NEW BEST-effekt. | Öppen | Valfri designförbättring | BEST sparas och visas; särskild NEW BEST-effekt saknas. | Separat designbeslut med kraschprioritet. |
| L05 | Enstaka överstyrda samplingar i tidigare AAC-videoexport. | CI-export mätt | Oberoende tekniskt verifierad | AAC i båda nya longplays: noll klippta samples; peak -1,863/-1,966 dBFS. | Export tekniskt verifierad i aktuell pipeline; ej fysisk analog klippning. |
| L06 | Ljudvariationen under längre spelomgångar är otillräckligt utvärderad. | Delvis | Kräver mänskligt test | Båda hela ljudspåren och registertiming analyserade. | Mänsklig långlyssning och fysisk ljudupplevelse kvar. |
| T01 | Begränsad cykelmarginal i renderingskerneln. | B5 CI-delverifierad | Delvis löst | SRow 71/74/66/72; 63 statiska linjevägar max75; INTIM min3 naturligt, 2 injicerat. | WT-B5-IV-002; global WCET/RIOT och fysisk latch ej bevisade. |
| T02 | Begränsad stackmarginal, tidigare uppmätt till $F9. | B5 CI-delverifierad | Oberoende tekniskt verifierad | CFG 5567 noder/6006 kanter; nästlat JSR-djup 2, SP FB och F9 guard intakt. | Ingen RAM-frigivning eller garanti utanför analyserad domän. |
| T03 | Playfield-upplösningen begränsar rälsens detaljrikedom. | Accepterad hårdvarubegränsning | Acceptabel hårdvarubegränsning | PF-cell 4 CC, kart- och markeringsoracle utan lågkontrastavvikelse. | Hårdvarugräns; mer detalj kräver ny kernel eller annan kompromiss. |
| T04 | TIA:s två players och två missiles begränsar individuella vagngrafiker. | Accepterad hårdvarubegränsning | Acceptabel hårdvarubegränsning | P0/P1/M0/M1 och NUSIZ/fallback verifierade inom testad domän utan försvinnande. | Fyra unika player-silhuetter samtidigt är inte etablerade; behåll reservvagnar. |
| T05 | Begränsningar vid samtidig positionering och färgsättning av flera objekt. | Delvis | Delvis löst | Same-Y, kopior, fallback och spritepositioner kontrollerade; inga rapporterade klippfel. | Ej fullständig global horisontell multiplex-/fysisk latch-bevisning. |
| T06 | Samtliga tänkbara kombinationer av input och rastertiming är inte uttömmande verifierade. | Öppen | Kräver fysisk hårdvaruverifiering | 68k aktiva frames, 71953 rasterframes med 262 linjer; 24,56m verkliga TIA-skrivningar grupperade. | Ej uttömmande inputsekvenser/global WCET; fysisk NTSC krävs. |
| V01 | Oberoende verifiering av G1T. | Utanför RESEARCH | Delvis löst | G1T-arkiv och hash jämförda; B5 oberoende native/CI-verifierad. | Inte en ny uttömmande verifieringskampanj av G1T som separat ROM. |
| V02 | Fullständig representativ G1T-longplay med faktiskt TIA-ljud. | Forskningsbevis | Delvis löst | Två nya representativa B5-longplays med verklig TIA-PCM/AAC, RESET i den andra. | G1T:s äldre film bevarad; detta är B5 och inte en ny G1T-film. Laststorlek 2 leverans i injicerat prov, inte naturligt i longplay. |
| V03 | Naturliga kollisioner med samtliga tre godsvagnar. | Omklassificering rekommenderas | Oberoende tekniskt verifierad | Konservativ BFS 2192 tillstånd, 2236 övergångar; 6/6 naturliga klasser och 16/16 injicerade fall. | Omklassificera onåbara klasser; ingen spelregeländring. |
| V04 | Mänskligt nybörjartest. | Öppen | Kräver mänskligt test | Automatiserad novice-profil, inte en människa. | Blindat mänskligt nybörjarprov utan hjälp. |
| V05 | Mänskligt experttest och långtidsbalans. | Öppen | Kräver mänskligt test | Modelljämförelse med F2/Q2/Q3/Q4/Q5, scoretak och faktiska profiler. | Mänskligt expert- och långtidstest kvar. |
| V06 | Test på fysisk Atari 2600. | Öppen | Kräver fysisk hårdvaruverifiering | Godkänd toolchain, Gopher 0.55.0 och Stella 6.7.1. | Ingen fysisk Atari 2600 använd. NTSC-konsoltest krävs. |
| V07 | Test av läsbarhet på olika bildskärmar och emulatorpaletter. | Öppen | Kräver fysisk hårdvaruverifiering | Avkodad video och utvalda bilder; pixel- och cellorakel. | Olika CRT/LCD, paletter och färgseende ej testade; även mänskligt prov. |
| V08 | Slutligt produktgodkännande. | Utanför RESEARCH | Olöst | Verifieringsdisposition PASS_WITH_LIMITATIONS, B5 fryst. | MAIN ensamt beslutar produktgodkännande efter fysisk/mänsklig kvalificering. |

## Nya fynd utanför 48-listan

- WT-B5-IV-001: defensiv domängräns i nodavkodare; 76/128 injicerade utomdomänfall ger next != FF. Giltig grafdomän sluten; inga naturliga vittnen.
- WT-B5-IV-002: minsta riktat uppmätta overscan INTIM 2, mot 3 i naturlig B5 och 4 i B1. Ingen uppmätt overflow. Global WCET återstår.
