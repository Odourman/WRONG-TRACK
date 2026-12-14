# 03 | Gameplay och konstnärligt kontrakt
Version 2026-12-15 / HEALTH AUTHORIZED. Läs med bindande design IX 7653001654 och playtestorder 7653623220. Fryst forskningslogik är inte slutlig produktcanon.

## Spelidé
Två likvärdiga lok på en Central Switches-karta, tre liv var. Samma regler mot AI i 1P och samtidig 2P. Tre slumpmässiga fria godsvagnar, mål max tre kopplade per tåg (nio vagnar + två lok samtidigt), inga reducerade antal för att dölja grafikproblem. Start på motsatta stationssidor/riktningar. Leverans vid station enda positiva poängkälla; forskningsregel +1 per faktiskt levererad vagn. Fullt tåg tar inte extra gods; samtidig claim samma plats ingen. Slump vid start/ersättning, inga förutsägbara fasta godsmönster. Grafen 56 noder/60 reciproka kanter, 8 korsningar; samma topologi/positioner, två synkroniserade bommar logisk66/72. Ingen ny väg, hitbox eller hinder utan mandat.

## Fryst forskningslogik
Vid ny kontakt från pre-contact load snapshot: lastat tåg tappar en vagn; tomt exploderar, -1 signed score, -1 liv. Sista vagnförlust är inte fatal. Båda kan drabbas atomärt; bommen drabbar enbart den felande. Lagliga samtidiga events hanteras enligt exakt kod/IX. Säker respawn vid egen stationsstart om liv kvar; bevara faktiska vänteläge och ordning. Match slutar när någon förlorar sista livet, högst signed poäng vinner även om eliminerad, lika poäng oavgjort; vinnarscore blinkar (båda vid lika enligt forskningsregel). SELECT ny match, mode retained enligt playtest; ingen tid, poänggräns, nivåprogression eller extra highscore/extra liv. Behåll faktiska regler inom grafikuppdrag. Ingen ny mekanik.

Öppna designproblem: ledare kan avsiktligt offra sista livet och ändå vinna; neutral/passiv match kan fortsätta obegränsat; scoreoverflow och extrema satureringsgränser ej slutproduktgodkända. Forskningsorder tillät begränsad saturation i prototyp, inte allmän obegränsad poäng eller slutlig policy. Ingen tyst ändring till survivor-wins/timer/antistall. Ingen produktpromotion på denna designbeskrivning.

## Godkänd visuell identitet
- RIM8-lok, individuella riktningar och färgidentitet. Bevara båda; negativa ytor är frånvaro av grafik, inte vit ink.
- Horisontell räls: SINGLE ROW, separerade kompakta punkter längs befintlig centerline. Vertikal räls: tvärgående sliprar. 90-gradershörn duger; rundning ej krav. Ingen ny kurvforskning. Se 7709511749, 7709783604, 7710821534.
- B1 centralstation (kandidat B + perrong): kompakt byggnad, tak, negativa ytor/entré, en sammanhängande linje under byggnaden. Perrong 40 TIA clocks, en scanline, 4 clocks utstick vardera sidan; $66A $00->$F8. Godkänd 7712371459. Form låst.
- B3C bom: öppet uppfälld sammanhängande arm vid sidan, stängt solid tvärarm över räls, tydlig stolpe. B2 randig underkänd. B3C godkänd form 7715326694; guld behålls som arbetsfärg tills vidare; ingen slutlig produktpalett. Ingen ändrad damage/gate logic.
- Godsvagnar: H9 primär grafisk referens ($0FE,$0FE,$1AB,$054), BALANCED lokal acceptabel referens under konflikt (inte färdig integrerad renderer). Hjul inåt mot Central Station, varje vagn orienteras efter eget segment. SPARSE/visad SHAPE FIRST underkända, V4 vertikal ej godkänd. Faktisk B3C grov renderer kvar och ej konstnärligt slutgodkänd. Ingen förlust av synlighet, färgidentitet, hela/delar frameflicker eller falska hinder. Tillfälligt OVERLAY I-undantag för valfria färgdetaljer upphörde vid stoppbeslut; ingen generell flimmerkoncession. Skillnad mellan verklig fysisk ocklusion och renderer-utelämning. Tidigare lokal dekorativ rälsförenkling begränsad till godkänt scope, ingen generell rätt att relabel skyddade pixlar.

## Färg
B5:s A/B/C selektiva färgkontrakt underkändes i spelkerneln; B4D färgspill och B5 GRAY global omfärgning är komparatorer. Användaren lutar åt guld, B3C förblir arbetsreferens. OVERLAY I provade röda P/M-överlägg, varningslampor, Blinds och tidsdelning; ingen spelkandidat klarade rasterkrav. Ingen slutlig färg eller flimmerkompromiss accepterad. Bevara former, ägarfärger, synlighet och farosignaler. Ny grafik kräver uttryckligt separat mandat. Mockup, syntetisk konflikt eller isolerad prob är inte spelgodkännande.

## HEALTH-skydd
Under aktuell HEALTH-order ska all befintlig B3C-grafik, synlighet, färg, spelregler, händelseordning och ljudvärden/ordning bevaras. Enbart verifierade semantikbevarande timing-/resursförändringar tillåtna; eventuella tids-/PCM-differenser redovisas. Inga nya bomlampor, vagnmasker, färger eller flimmer.
