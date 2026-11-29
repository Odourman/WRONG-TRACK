# Known limitations

- This is a playable development candidate. It is not a finished, human-tested release.
- Current Gopher2600 0.57.2 HEADLESS coverage is bounded to one successful freight junction and one hazard collision in each TV region. Restart after Game Over, repeated rounds, long sessions, and unusual input sequences remain untested.
- No Stella run or physical Atari 2600/RetroN 77 hardware run has been completed.
- The title and Game Over screens have no readable text. Score, lives, round, and delivery progress are not rendered numerically; game logic tracks these values in RAM.
- The current playfield is a fixed four-lane route board. The locomotive does not visibly travel horizontally, wagons are not simulated, and the design does not include stations or moving traffic.
- The freight and hazard are static markers between junctions; only their lanes are selected by the pseudorandom sequence. The hazard is a small ball sprite and needs visual fairness review.
- Input uses Up/Down to choose a lane and Fire to arm that lane for the next junction. There is no separate on-screen switch geometry or lane label.
- Junctions are counted in rendered frames. PAL gameplay therefore advances more slowly in real time than NTSC; region speed compensation is not implemented.
- Audio register values are written, but sound quality and event audibility have not been reviewed.
- No cycle histogram, stack high-water measurement, or extended RAM stress test is included.
