# Mechanics map

Open `index.html` in a browser. It covers 15 concepts, 51 systems, 103 mechanics and 264 details, and 154 of the details link to a source.

To change it, edit `tree.txt` and run `python3 build.py` in this folder. `page.html` is the layout. In `tree.txt`:

- `#` concept, purpose, risk
- `##` system, priority (`F` build first, `L` later, `A` avoid for now), note for this game
- `###` mechanic
- `-` detail, with an optional `@source` listed in `build.py`
