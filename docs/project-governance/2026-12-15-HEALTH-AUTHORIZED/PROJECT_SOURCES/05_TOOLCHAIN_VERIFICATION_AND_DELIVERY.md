# 05 | Toolchain, verifiering och leverans
Version 2026-12-15 / HEALTH AUTHORIZED.

## Gemensam godkänd toolchain
https://drive.google.com/drive/folders/1Kk5e-WePyS9Abz8On0nRBGpcWVuBvh4F . Vid snapshot listades V1 binary kit `atari2600-official-binary-toolchain-linux-amd64.zip` 13614509B, ID 1ynafxW-TcJlP6iwzGXKZRqyXzIQ43mb7, rapporterad SHA256 b33c322b4671e0b8343373d859f60b34105e1941a2d64c29c8a41dd44e36794b. Kontrollera live godkänd version/identitet och faktiska bytes före nativearbete. X11 helper https://drive.google.com/file/d/1gRmPef2MdPmMY-9YrJYJRSOFPG-vaeNC/view 1999B, rapporterad SHA256 9f9ea24ba4455e2def84802a656775fabded7c90c19975fad296593804427c37. Återställ självständigt saknade filer via Drive/bootstrap. Använd helper för X11/ImageMagick, kvalificera backend, ändra inte godkänt kit. Undvik upprepad installation/felsökning. Kräv färsk verklig SMOKE_PASS inkl DASM/Gopher/Stella/joystick enligt toolchain. Projektspecifik instrumentation/debugger/breakpoints är separat kvalificering. Om stopp: bevara rålogg och konkret blockerare; ingen falsk PASS.

## Verifieringsnivåer
1. Hostanalys: geometri, matematik, källkod, timinghypotes; inte native.
2. Isolerad native: verklig ROM/raster och raw RGB/trace, inte livegame.
3. Matchad fixture: injicerade seed/state/overlap; redovisa alla ingrepp, täljare/nämnare, okända par separat. Jämför samma epoch.
4. Ordinarie spelbar ROM: faktisk gameplay, normal hastighet, native snapshots och TIA-ljud. Ingen host composite. Different seeds/epochs inte matchad pixelPASS. Audio alignment ≠ exakt effektsync. Callback ≠ emulerat frame index utan bevis.
5. Full resursverifiering: samtliga faktiska kostnader inklusive setup, dispatch, branches/pages, RAM lifetimes, bank placement, stack/guards, timer-to-zero; worst cases; raster och bus. Samplad PASS inte komplett WCET. Physical TIA inte automatiskt emulatorPASS.
6. Oberoende VERIFICATION: separat från utveckling och MAIN intake; exakt fryst kandidat och kontrakt. Reparera inte objektet under verifiering. Ingen release utan separat MAIN/användarbeslut och krav uppfyllda.

## Testmatris och nästa rekommenderade tekniska kontroll
Exakt B3C som arbetsbas, B4D/B5 GRAY och overlay-negativ endast jämförelser, NTSC F6 16384, 128B, ingen extra RAM. Båda gate positioner66/72 och open/closed, station tak/vägg/perrong, B3C:s guldfärgade räls och alla skyddade objektpixlar i rå RGB. Separera wrong hue, unauthorized spill, missing/extra pixel, fysisk overlap och faktiskt färgägarskap; normaliserad RGB enbart geometrikontroll. Täta vagnar och båda lok, svängar, transitioner, leverans, collision/loss/respawn, SELECT där relevant. After Contact/UpdateEvents/Goods event epoch och fas16 visible-count får inte felaktigt jämföras. 10800 checkpoint-suite, 1800 rasterprov, 7 ärvda abnormal och en timerflagga från B3C; B4D 3240/10800, 540/540 normala prefix re-kvalificerar inte tidigare fel. B5 GRAY slutförde10800/10800,1793/1800 normala raster. Overlay TRY/HUD vardera10800/10800 sampled state,1751/1800 normala;42 nya 263-line observations. WT-TIMING-001 och WT-OVERLAY-001 registrerade; aktuell HEALTH auktoriserar endast WT-TIMING-001-reparation och semantikbevarande optimering, WT-OVERLAY-001 enbart diagnostik. I HEALTH: lokalisera första deadline-/timeravvikelse från verklig busspårning och reproducerbara fall; jämför dispatch-only control utan att integrera overlays. Mät även hela följdkedjan och deadlines; ingen ny regression. Avsluta vid blockerad grind enligt order.

## Handoff-minimum
- Identitet: arbetsorder, roll, exakt bas commit/SHA256, kandidat commit/hash/byteformat, source/bank deltas och faktisk smoke.
- Reproducerbara build/test-kommandon, versionsidentitet och verktygslås; rådata/loggar, negativa försök, fixture definitions, orakel, hash-manifest och archive CRC.
- Autentiska original- och integer-scaled bilder, faktisk normal-speed video med TIA-ljud, sikta >=3 min för kvalificerad kandidat. Styrmetod, bildantal, sync/coverage-limits.
- Exakta resultat, mismatches, unmatched, timeouts, begränsningar och gate-disposition; särskilj rapporterat, reproducerat och oberoende verifierat.
- Additiv isolerad GitHub-gren, Google Drive arkiv; verifiera läsback, SHA-256, Git blob/commit/head, länkar. Inget överskrivande av frysta ROM eller historik. Handoff på issue #2. Om avbrott, bevara checkpoint, återställ endast saknat och fortsätt samma mandat. Ingen ny fas utan separat beslut.

HEALTH G3 enligt https://github.com/Odourman/WRONG-TRACK/issues/2#issuecomment-7717932546: alla sju vittnen och 10800 checkpoints, timer-/beamfasgrid, full eventregression och naturlig controller-only stress (mål >=1M kompletta frames om möjligt), separat timing/semantikorakel, stock Stella/Gopher, fullständigt resursledger och timing-only checkpoint. Ingen ny regression, ingen falsk fullständig WCET eller fysisk/oberoende PASS.
