# Scripts behind the research numbers

Throwaway code from the planning research, kept so that the numbers can be checked. It is not game code. Rerun on 30 December 2026.

## standoff (Python 3, no packages except where noted)

Players are 0, 1 and 2 (A, B and C). `(1, 2, 0)` means A aims at B, B at C and C at A.

| File | What it shows | Used in |
|---|---|---|
| `rules_table.py` | The table of outcomes: shots together or in random order, equal and unequal guns, two players teaming up on the third, and which plans are stable. "cont False" is the table; "cont True" plays on after an all-miss draw | `docs/research/design.md` |
| `equal_guns.py` | With equal guns the target makes no difference: 32.4%, 6.8% and 58.0% of the pot. Includes a random check. Run it from this folder | same |
| `attacker_reward.py` | The reward for dropping whoever aimed at you: 28.4% against 24.3% with a 25% cut. **One draw only: two survivors split the pot without a second draw** | same |
| `attacker_reward_two_draws.py` | The same with the real second draw between two survivors. The gap is 2.6 points if only first-draw attackers count, and 4.7 if attackers in either draw count | Issue #38, which uses the second rule (4.7) |
| `first_pass_exact.py` | An earlier, separate calculation, used as a cross-check | |
| `first_pass_mixed.py` | An earlier search for mixed strategies. Needs numpy. It did not finish in 100 seconds in the rerun, and no published number depends on it | |

## server-tick (Node 22)

`bench.mjs`: 60 players and 40 others in one zone, with nearby checks and binary changes. No pathfinding, combat, sockets or storage. Times change from run to run; the byte counts don't.

## bundles (Node 22)

`sh build.sh` bundles four small entries with Vite and esbuild and prints raw and Brotli bytes: `gl.js` (three.js WebGL), `gpu.js` (three.js WebGPU), `nc.js` (navcat), `rc.js` (recast-navigation). `q.mjs` and `browser-share.cjs` read browser support data.
