import csv, pathlib, collections
D=pathlib.Path(__file__).parent;R=D.parent
rows=list(csv.DictReader((R/'SOLUTION_MATRIX_48_CONVERGENCE.csv').open(encoding='utf-8-sig')))
labels={'T':'Oberoende tekniskt verifierad','D':'Delvis löst','F':'Kvarstående tekniskt fel','H':'Acceptabel hårdvarubegränsning','O':'Valfri designförbättring','M':'Kräver mänskligt test','P':'Kräver fysisk hårdvaruverifiering','X':'Olöst'}
data='''G01|D|COLUPF-puls i lokal signalkernel; statisk tabell och faktiska TIA-skrivfönster, raster PASS.|Lokal färg förbättrad; fortsatt färgberoende. Mänskligt och fysiskt läsprov.
G02|D|Fullastat tåg, NUSIZ och två missilebredder; spriteorakel utan förlust i kampanjen.|Individuella silhuetter inte kompletta; bevara tillförlitlig rendering.
G03|H|Ny enkelrälsbank: 193/193 celler och 196 länkar, äldre bank använder dubbelräls.|4 color clocks per PF-cell; mjukare kurvor kräver annan teknik. Äldre bankens hela visuella korridor ej formellt bevisad.
G04|D|Alla 12 växelalternativ över kampanjen; bildanalys och markörer.|Läsbarhet för människor och vald riktning kvar.
G05|D|Båda stationernas noder, leveranser och bildceller verifierade.|Symbolernas betydelse ska testas utan instruktion.
G06|D|Godspositioner 56/89/8b, pickup och formkodade markörceller; last 0–3.|Igenkänning av godsmarkörer behöver mänskligt prov.
G07|D|Vertikal mask i P0; positions- och pixelkontroller utan fel.|Visuell igenkänning som lok behöver mänskligt prov.
G08|D|Alla 24 faser och kraschpositioner verifierade; representativa videorutor granskade.|Sen grå avtoning är diskret; perceptuell röktolkning ej bevisad.
G09|M|Färgkombinationer och formkodning observerade; lokal signal fortsatt färgberoende.|Testa färgseendevariation och riktiga skärmar; ej godkänd tillgänglighet.
G10|D|Två strategiskt olika kartor, all-level replay, bank0 omväg; ingen tredje karta.|Mänsklig upplevelse av variation återstår.
B01|T|Cautious 12 500 aktiva frames, 42 säkra leveranser, noll krascher, L9 och L9-reset.|Riskfri väg är avsiktligt tillåten; utvärdera om den är engagerande.
B02|M|Periodiskt bommönster exakt enligt modell; växel och bom observerade.|Förutsägbarhet och upplevd utmaning måste bedömas mänskligt.
B03|D|Bank0 säker retur 3→7 noder, 68/66 nåbara noder per karta; båda bankerna valda naturligt.|Två kartor finns kvar; tredje karta endast separat designbeslut.
B04|O|L9-tak och fortsatt progression/reset verifierade.|Utökad svårighetskurva kräver MAIN-beslut och mänskligt prov.
B05|T|Q4: L1–2 en kredit, L3–9 lastkrediter; 1404 injicerade leveransfall PASS.|Teknisk Q4-implementering godkänd, inte produktbalans. G1T-regel ej ändrad.
B06|D|9999-mättnad och BEST verifierade i riktade fall.|Tid till tak för mänskliga experter ej verifierad.
B07|M|144 oberoende modellerade körningar, sex nya seeds; B5 novice 3/6 till L9.|Ingen mänsklig balans eller final Q4-acceptans.
B08|D|Alla tre pickup-noder nåbara och faktiskt observerade.|Placeringarna är fortsatt fasta; variation är designfråga.
B09|O|Inga nya hinder/bonusobjekt i B5.|Kräver separat designbeslut och regression.
B10|M|Automatiserade modeller och emulatorreplay, inte mänsklig långtidsupplevelse.|Mänskligt långtidsprov och frivilliga omspelningar.
U01|D|Titel, FIRE-start och skärmbyte verifierade; instruktionerna är begränsade.|Risk/kvot bör förklaras utan ökad texttäthet, efter användartest.
U02|M|Båda leveransvägarna, poäng, last och återkoppling verifierade tekniskt.|Nybörjare måste kunna tolka risk utan muntlig hjälp.
U03|D|Lokal COLUPF-puls och statisk formkodning; båda kartornas bildceller testade.|Dynamisk signalbetydelse är fortsatt färgberoende.
U04|X|Ingen verifierad fullständig dynamisk vald-rutt-indikator.|Kräver separat design och timingkvalificering.
U05|T|B4 360 HUD-fel, B5 noll; 24 extra start/RESET-negativfel B4; B5 15140/15140.|LVL n:r och initialisering tekniskt verifierade; mänsklig begriplighet öppen.
U06|D|Pip-masker/HUD-värden kontrollerade i kampanjerna.|Självförklarande symboler och titelförklaring ej mänskligt kvalificerade.
U07|D|Kollisionsklass, plats och 24-fasers explosion kontrollerade.|Om spelaren förstår orsaken kräver användartest.
U08|M|Faktisk titelskärm granskad; texttäthet observerad.|Lästid och begriplighet hos nybörjare måste mätas.
L01|D|AUDF0 fasberoende, volymkontroller, faktisk PCM och AAC analyserade.|Om variationen förbättrar motorljudet kräver lyssningsprov.
L02|M|297416 registervärdeskontroller utan fel, två fulla PCM/AAC-analyser.|Ingen subjektiv ljudkvalitetsacceptans.
L03|T|Sfx6 och nivåövergångar kontrollerade i modell, emulator och registeraudit.|Musikalisk kvalitet och fysisk TIA ej bedömda.
L04|O|BEST sparas och visas; särskild NEW BEST-effekt saknas.|Separat designbeslut med kraschprioritet.
L05|T|AAC i båda nya longplays: noll klippta samples; peak -1,863/-1,966 dBFS.|Export tekniskt verifierad i aktuell pipeline; ej fysisk analog klippning.
L06|M|Båda hela ljudspåren och registertiming analyserade.|Mänsklig långlyssning och fysisk ljudupplevelse kvar.
T01|D|SRow 71/74/66/72; 63 statiska linjevägar max75; INTIM min3 naturligt, 2 injicerat.|WT-B5-IV-002; global WCET/RIOT och fysisk latch ej bevisade.
T02|T|CFG 5567 noder/6006 kanter; nästlat JSR-djup 2, SP FB och F9 guard intakt.|Ingen RAM-frigivning eller garanti utanför analyserad domän.
T03|H|PF-cell 4 CC, kart- och markeringsoracle utan lågkontrastavvikelse.|Hårdvarugräns; mer detalj kräver ny kernel eller annan kompromiss.
T04|H|P0/P1/M0/M1 och NUSIZ/fallback verifierade inom testad domän utan försvinnande.|Fyra unika player-silhuetter samtidigt är inte etablerade; behåll reservvagnar.
T05|D|Same-Y, kopior, fallback och spritepositioner kontrollerade; inga rapporterade klippfel.|Ej fullständig global horisontell multiplex-/fysisk latch-bevisning.
T06|P|68k aktiva frames, 71953 rasterframes med 262 linjer; 24,56m verkliga TIA-skrivningar grupperade.|Ej uttömmande inputsekvenser/global WCET; fysisk NTSC krävs.
V01|D|G1T-arkiv och hash jämförda; B5 oberoende native/CI-verifierad.|Inte en ny uttömmande verifieringskampanj av G1T som separat ROM.
V02|D|Två nya representativa B5-longplays med verklig TIA-PCM/AAC, RESET i den andra.|G1T:s äldre film bevarad; detta är B5 och inte en ny G1T-film. Laststorlek 2 leverans i injicerat prov, inte naturligt i longplay.
V03|T|Konservativ BFS 2192 tillstånd, 2236 övergångar; 6/6 naturliga klasser och 16/16 injicerade fall.|Omklassificera onåbara klasser; ingen spelregeländring.
V04|M|Automatiserad novice-profil, inte en människa.|Blindat mänskligt nybörjarprov utan hjälp.
V05|M|Modelljämförelse med F2/Q2/Q3/Q4/Q5, scoretak och faktiska profiler.|Mänskligt expert- och långtidstest kvar.
V06|P|Godkänd toolchain, Gopher 0.55.0 och Stella 6.7.1.|Ingen fysisk Atari 2600 använd. NTSC-konsoltest krävs.
V07|P|Avkodad video och utvalda bilder; pixel- och cellorakel.|Olika CRT/LCD, paletter och färgseende ej testade; även mänskligt prov.
V08|X|Verifieringsdisposition PASS_WITH_LIMITATIONS, B5 fryst.|MAIN ensamt beslutar produktgodkännande efter fysisk/mänsklig kvalificering.'''
by={}
for line in data.splitlines():
 i,c,e,r=line.split('|');by[i]=(labels[c],e,r)
assert len(rows)==len(by)==48 and set(by)=={r['ID'] for r in rows}
fields=['ID','Problem enligt MAIN','Tidigare konvergensstatus','Oberoende B5-klassificering','Evidens','Kvarvarande acceptans']
new=[dict(zip(fields,[r['ID'],r['Problem enligt MAIN'],r['Konvergensstatus'],*by[r['ID']]])) for r in rows]
with (R/'SOLUTION_MATRIX_48_B5_INDEPENDENT.csv').open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(new)
counts=collections.Counter(r[fields[3]] for r in new)
md=['# WRONG TRACK! – 48 individuella problem-ID:n, oberoende B5-verifiering','', 'Exakt B5, SHA-256 `781de24c3de965c562c24aef6789fe7092062b85e766f327e2194eb7ee577a48`. Klassificering avser denna verifiering; ingen produktacceptans. En primär kategori per ID. Delvis löst kan innefatta kvarvarande mänskligt/fysiskt prov.','', '## Summering','']+[f'- {k}: {v}' for k,v in sorted(counts.items())]+['','| '+' | '.join(fields)+' |','|'+'---|'*len(fields)]+['| '+' | '.join(r[k].replace('|','\\|') for k in fields)+' |' for r in new]+['','## Nya fynd utanför 48-listan','','- WT-B5-IV-001: defensiv domängräns i nodavkodare; 76/128 injicerade utomdomänfall ger next != FF. Giltig grafdomän sluten; inga naturliga vittnen.','- WT-B5-IV-002: minsta riktat uppmätta overscan INTIM 2, mot 3 i naturlig B5 och 4 i B1. Ingen uppmätt overflow. Global WCET återstår.','']
(R/'SOLUTION_MATRIX_48_B5_INDEPENDENT.md').write_text('\n'.join(md),encoding='utf-8');print(counts)
