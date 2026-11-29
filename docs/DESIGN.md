# Gameplay design

## Route loop

The locomotive advances automatically across the screen. At the next junction the player steers the switch lane with Up/Down and arms the choice with a new Fire press. If armed, the locomotive changes to the selected route at the junction. A red hazard lane costs a life if crossed. Freight appears on one route and is collected when the train reaches it; the attached wagon stays behind the locomotive. Deliveries score five points at the depot. Four deliveries advance the round and grant one life, up to five. After the second delivery wave the train and route clock step twice per frame.

The route order is generated from an 8-bit LFSR. Freight and hazard positions vary by route. A successful run therefore asks the player to read the board, choose a lane, and time the switch under pressure. The route resets quickly to keep decisions frequent.

## Presentation and hardware

- Four horizontal playfield tracks use the TIA playfield registers.
- P0 is the moving locomotive; P1 changes from freight to an attached wagon; the TIA ball marks the hazard.
- The top strip displays a four-digit decimal score or a five-letter title.
- The Game Over strip displays the best score held for the current power-on session.
- TIA audio channel 0 emits route, pickup, delivery, and collision cues.
- Four F6 banks contain separate track palettes and background colors; the game changes themes after every four deliveries.
- RIOT RAM uses addresses `$80-$BF`; stack remains on the 6502 page 1.
