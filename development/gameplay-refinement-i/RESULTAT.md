# WRONG TRACK! — Gameplay Refinement I
**Rekommenderad speltest-ROM: A, NTSC F6, 16 384 byte.**
SHA-256 `e110088b870bd6168650d44bb2c0d6e4ea64b3f6f895434841db8352530f8092`.
Källbasen Större explosion `cc6483a9…` är byteidentiskt återbyggd. Färsk gemensam SMOKE_PASS, två rena byteidentiska A-byggen. Ingen merge, release eller fysisk/oberoende slutverifiering.

## Valet av väntetid
Fyra naturliga emulatorband per variant: två 1P mot spelets AI, två 2P med styrpolicyer som bara skickar joystickkommandon. 57 600 tolkningsbara körsteg per variant inklusive titlar/resultat; tidsstatistik nedan tar inte med pausad resultatskärm. Medelintervall är mellan leveranshändelser, inte mellan enskilda vagnar i samma leverans.

| Variant | 0 / 1 / 2 / 3 fria (%) | Medel fria | Längsta godstomhet | Mellan leveranser | Medel match* |
|---|---|---:|---:|---:|---:|
| Fryst | 0,0 / 0,1 / 2,7 / 97,2 | 2,97 | 0,0 s | 3,48 s | 40,7 s |
| **A, cirka 2–4 s** | **17,9 / 54,8 / 21,1 / 6,3** | **1,16** | **6,57 s** | **5,51 s** | 34,2 s |
| B, cirka 4–6 s | 35,5 / 51,1 / 7,4 / 6,0 | 0,84 | 9,97 s | 6,45 s | 34,7 s |
| C, cirka 6–8 s | 45,9 / 45,0 / 4,5 / 4,7 | 0,68 | 10,53 s | 7,77 s | 38,5 s |
| D, cirka 8–12 s | 60,1 / 30,3 / 3,4 / 6,2 | 0,56 | 13,65 s | 10,48 s | 34,3 s |

*Endast avslutade matcher i just dessa fyra styruppsättningar. A gav 23 slut genom eliminering, 0 poängslut i jämförande körningar, men 15-poängsslut bekräftades i separata naturliga fullmatcher. Automatpolicyerna är inte lika starka i de två sätena; se uppdelningen per läge, säte och policy i rådata. Därför dras ingen slutsats om mänsklig vinstfördel. A ger oftast något att tävla om, men sällan ett fullastat fält. B är användbar som en mer avsiktligt gles jämförelse.

## Teknisk verifiering
- A: 57 580 mogna match-/menybilder på fyra inspelade band i Gopher2600, alla 262 linjer; motsvarande Stella-matris utan mogna rasteravvikelser. Jämförelse A–D och fryst ROM: 288 000 körsteg totalt i Stella. 84 riktade Stella-regelprov med start, SELECT, poäng 1–3, tak 15, samtidig 15, liv, lastförlust, oavgjort; 10 separata Gopher-arbiterprov av kombinerade sammafas-fall. 16 fullbilder för HUD-värden jämfört med bas, 26 resultatbilder med rätt färg.
- Separat native scheduler-matris per variant: väntetider för 1/2/3 och gemensam 1+2, två samtidiga lastförluster utan timeromstart, blockerad behörighetsmask utan RNG-konsumtion, giltig placeringsmask, konstruerat 9-vagnars/2-loksfall med nio giltiga ritpositioner under 13 rasterbilder. Detta är inte ett påstående att nio vagnar normalt förekommer under den nya försörjningen.
- Återanvänder två tomma högpoängbyte, 128 byte fysisk RAM. Max observerad stack 7. Standard F6-gateways. VSYNC börjar rad 258, VBLANK släpps på rad 35 eller 36; ordinarie RIOT-timerladdningar oförändrade. Minsta observerade ingångsvärde INTIM vid de loggade väntlooparna: 2 VBLANK, 3 overscan. Dessa är mätvärden, inte ett universellt WCET-bevis. Den stabila aktiva motorvägen före upphämtningsgrenen behåller 14 cykler, och köns decrement lägger 10 CPU-cykler när den tickar, 6 när klockan är noll. Banklayout/ritdata i layout.json. 16 384 byte kvar; antal ändrade offset per bank 171/492/1095/736 (inklusive flyttad kod, inte nettohöjning av ROM).
- Rörliga bilder: kontinuerlig 3:02 från exakt A, autentisk 60 fps och TIA-ljud. Loggade 42 individuella återkomster och 28 poänghändelser, två naturliga elimineringar. Bildrutorna kontrollerade med input, RAM, bild och avkodad MP4. 622 vagnobservationer gick inte att särskilja under överlapp eller utanför strikt pixelidentifiering; de räknas inte som verifierade observationer. Kortare oklippta filmer visar rött 15–12 med liv kvar och turkos seger när rött leder 11–9 men förlorar sitt sista liv.
- Avvisade försök: först använde AI en väg som kunde bli gammal när placeringspoolen upptog scratch; verkligt vittne gick till ogiltig nod och gav 310/75/263 linjer. Beräkningen görs nu på nyss fastställd nod. Flyttad CGSiteID-tabell gjorde en godspunkt omöjlig att plocka upp; tabellens hela 139-byte-layout återställd. HUD-omläggning flyttade en fast banköverlämning och ändrade två rader; adress $FEB8 och ursprunglig fas återställda. Väntande gods användes först som ljudtrigger; nu markeras bara verklig upphämtning under aktuell fasepok. Inga sådana preliminära ROM-versioner används som kandidat.
