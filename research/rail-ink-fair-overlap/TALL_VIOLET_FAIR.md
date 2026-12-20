# WRONG TRACK! – TALL VIOLET FAIR

Status: speltestkandidat. Ingen merge, release eller produktpromotion. Fysisk Atari och oberoende slutverifiering: NOT_RUN.

- Källcommit: `016179832c8d80601bd05cd2a0293095d94cdf85`.
- ROM: NTSC F6, 16 384 byte. SHA-256 `ecdb720ca9a74abf118576518afa90cae6a533086dccc35424cea4506ecdce82`.
- Fryst TALL VIOLET: `79ae49fe24fa413277d7b6af5d6d4a48df365b4f`; SHA-256 `a2b2f3e58b4838750048e854f70f7daca1b6d0961168c27049229793be7fe851`.
- Två rena DASM-byggen från den publicerade källcommiten blev byteidentiska med leverans-ROM. SMOKE_PASS med gemensamma verktyg och officiell X11-bootstrap.

## Rälsfärg

| NTSC TIA | Uppmätt RGB i Stella | OKLab-avstånd till #343DA0 | Räls/svart (digital luminanskontrast) | Simulerad ockraförskjutning |
| --- | --- | ---: | ---: | ---: |
| $8C, TALL VIOLET | #6A75EE | 0,2003 | 5,39:1 | 0,1680 |
| $84 | #2428B0 | 0,0559 | 2,01:1 | 0,1082 |
| $86 | #373DC1 | 0,0533 | 2,60:1 | 0,1236 |
| **$94, vald** | **#244CA7** | **0,0389** | **2,67:1** | **0,0946** |

Färgerna provades i riktiga emulatorbyggen. Den valda rälsen låg närmast målet i OKLab bland dessa prov och gav minsta beräknade färgförskjutning i en enkel linjärljusmodell (50 % ockra plus 50 % räls jämfört med 50 % ockra plus 50 % svart). Det är inte ett uppmätt synintryck; analog bild, annan palett och skärm kan ge annan upplevelse. Ändringen är avsiktligt mörkare, så riktig speltestbedömning av läsbarheten kvarstår. Vagnarnas TIA-färg $FA (#CDAF4A i Stella) är oförändrad. De tre färgtesterna ändrade vardera 1 509 386 rälsbildpunkter och inga andra pixlar i de 895 jämförda bildrutorna.

## Överlappning och regression

Båda aktiva loken måste ha identisk X/Y och giltig, identisk riktning. En bit som tidigare var oanvänd av spelmekaniken i Joy1 skiftas bara vid full överlappning; den väljer vilket loks renderingspekare som ska visa blank grafik i just den bildrutan. Normal renderingsuppsättning görs på nytt varje bildruta, inklusive den första efter separation. Vagnar, kollisionslogik, rörelse, spellogik och ordinarie färgprioritet utanför villkoret ändras inte. Samma position med olika riktning aktiverar inget byte. Ingen ny RAM-byte. ROM-diff: 107 byte ändrade, 12 i bank 0, 95 i bank 3, noll i bank 1 och 2.

- **Stella**: 28 490 mogna bildrutor per version i huvudproven och fyra riktade meny-, passiv- och RESET-prov, samtliga 262 rasterrader. 10 472 naturliga överlappningsbildrutor, exakt 5 236 per lok. Bildfönster vid början och slutet kontrollerade faktisk RGB; endast de avsedda lokpixlarna bytte färg relativt färgvarianten utan överlappningsfix. Båda loken ritades normalt från första separerade renderingen (bildruta 14 582). Matchande PCM i inspelade jämförelsefönster.
- **Gopher2600**: 50 000 bildrutor per version, 49 990 mogna med exakt 262 rasterrader. Ett annat naturligt överlappningstest gav 1 241 bildrutor per lok; 22 bildrutor på exakt samma plats men i motsatt riktning med oförändrad visning i det tvåspelartestet. RAM matchade utom visningsbiten och samtliga 216 070 observerade TIA-ljudskrivningar matchade i värde och timing. Stackdjup högst 7 byte i observerade körningar; skyddade RAM-markörer intakta. Lägsta observerade RIOT INTIM vid VBLANK-/overscangränserna: 7/2.
- Jämförelsebilderna består av autentiska Stella-bildrutor med exakt samma styrinput. Spelvideon använder faktisk Stella-bild och emulerat TIA-ljud. Den klipper mellan testfönstren och visar både överlappning och separation.

## Reproduktion

Bash `source/build.sh /ny/katalog` i evidenspaketet (ange godkänd DASM med miljövariabeln `DASM`). Native-spåren finns i `native/` och går att ompröva med `python3 compare-gopher.py`; riktade Stella-spår med `python3 compare-targeted.py`. För full färgpixelregression kan de stora BGRA-fönstren återbildas från test-ROM:arna och styrtapen med `tools/stella-window.py`; se REPLAY.md. Emulatorspåren samlades med extern styrinput och passiva observatörer, utan ändring av kandidatens ROM. SHA256SUMS.txt avser levererat repro- och evidensmaterial.
