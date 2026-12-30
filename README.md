# The Far Line

*Working title.* A violent, stylized western MMO for browsers, on PC and phone, drawn from spaghetti westerns, weird westerns and tall tales rather than history.

> In this world, things last only as long as people tell stories about them.

Towns nobody visits fade. Legends are hard to forget, and as easy to kill as anyone. Somewhere past the end of the railroad, something is doing the forgetting.

**Status:** planning. There is no game code yet.

## Read in this order

1. [Vision](docs/VISION.md): what the game is
2. [Version 1 scope](docs/V1_SCOPE.md): what the first release holds, and what it doesn't
3. [Tone](docs/TONE.md): violence, death, moral grey, and what counts as homage
4. [Decisions](docs/DECISIONS.md): what is settled, the working defaults, and the questions only the owner can answer
5. [World bible](docs/WORLD_BIBLE.md): the index to nine regions and 576 places
6. [Spine](docs/world/SPINE.md) and [story](docs/world/STORY.md): the rules of the world and the main story. **These and the region pages give away every secret**
7. [The nations](docs/world/NATIONS.md): the Orrimay, the Tolvat and the Hessik
8. [Research for version 1](docs/research/): servers, data, phones, sound, law, design, death and operations, with sources
9. [What MMO history teaches](docs/RESEARCH.md) and the [mechanics map](docs/mechanics/)

The plan itself is in [Issues](https://github.com/chz160/the-far-line/issues), one milestone at a time.

Region pages are written from `docs/world/data/`. Edit the data, then run `python3 tools/world.py check` and `python3 tools/world.py render`.

## First thing to build

A three-way standoff: one graveyard, three players, one piece of music, under a minute long. It tests the camera, art, score and live multiplayer together, before any of the wider world exists.
