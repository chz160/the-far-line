#!/usr/bin/env python3
"""Check and render the world bible.

  python3 tools/world.py check [region-slug]   check the data
  python3 tools/world.py render                write docs/world/<region>.md
"""
import json, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / 'docs/world/data'
SLUGS = ['mudwater-hills', 'big-grass', 'dollars-desert', 'la-frontera', 'white-pass', 'dry-gulch', 'the-hollow', 'the-far-line', 'the-territory']
V1 = {'mudwater-hills': (3, 6, 40, 15, 10), 'dollars-desert': (3, 6, 40, 15, 10), 'the-territory': (2, 3, 12, 4, 4)}
KINDS = {'towns': 3, 'landmarks': 6, 'stops': 40, 'secrets': 15, 'quests': 10}
NEED = {
    'towns': ['name', 'pitch', 'layout', 'services', 'keepers', 'people', 'fade', 'revive', 'connects', 'v1'],
    'landmarks': ['name', 'see', 'question', 'answer', 'connects', 'v1'],
    'stops': ['name', 'see', 'question', 'do', 'connects', 'v1'],
    'secrets': ['name', 'where', 'found_by', 'truth', 'reward', 'connects', 'v1'],
    'quests': ['name', 'giver', 'hook', 'turn', 'choice', 'lives', 'places', 'solo', 'v1'],
}
TOP = ['name', 'summary', 'approach', 'layout', 'history', 'forgetting', 'dangers', 'animals', 'goods', 'weather', 'palette', 'music', 'phrases']

def load():
    return {s: json.loads((DATA / f'{s}.json').read_text()) for s in SLUGS if (DATA / f'{s}.json').exists()}

def drafted():
    t = (ROOT / 'docs/WORLD_BIBLE.md').read_text()
    return set(re.findall(r'^\| \*\*(.+?)\*\* \|', t, re.M)) - {'Total'}

def spine():
    return {'Harrow', 'The Quiet Engine', 'Cornelius Thrale', 'Adeline', 'The Hush', 'The Meridian & Far Railway', 'The Tellers', 'The Long Memory',
            'The Unlisted', 'The Assay Company', "The Drovers' Table", 'The Devil', 'The Photographer', 'The Salesman', 'The Horse With No Rider',
            "The Boy With Tomorrow's Paper", 'Main story', *[json.loads((DATA / f'{s}.json').read_text())['name'] for s in SLUGS if (DATA / f'{s}.json').exists()],
            'Mudwater Hills', 'Big Grass', 'The Dollars Desert', 'La Frontera', 'White Pass', 'Dry Gulch', 'The Hollow', 'The Far Line', 'The Territory'}

def check(only=None):
    w, bad = load(), []
    names = {}
    for s, r in w.items():
        for k in ('towns', 'landmarks', 'stops', 'secrets'):
            for p in r.get(k, []): names.setdefault(p.get('name'), []).append(f'{s}/{k}')
    known = set(names) | drafted() | spine()
    low = {k.lower() for k in known if k}
    for n, where in names.items():
        if len(where) > 1 and not (n in ('Dry Gulch',)): bad.append(f'duplicate place name {n!r}: {where}')
    for s in SLUGS:
        if only and s != only: continue
        if s not in w: bad.append(f'{s}: no data file'); continue
        r = w[s]
        for k in TOP:
            if not r.get(k): bad.append(f'{s}: missing {k}')
        for k, n in KINDS.items():
            got = r.get(k, [])
            if len(got) != n: bad.append(f'{s}: {k} has {len(got)}, needs {n}')
            for p in got:
                for f in NEED[k]:
                    if f not in p or p[f] in ('', [], None): bad.append(f'{s}: {k} {p.get("name")!r} missing {f}')
                for c in (p.get('connects') or []) + (p.get('places') or []):
                    if c.lower() not in low: bad.append(f'{s}: {p.get("name")!r} links to unknown {c!r}')
            want = V1.get(s, (0,) * 5)[list(KINDS).index(k)]
            have = sum(1 for p in got if p.get('v1'))
            if have != want: bad.append(f'{s}: {k} has {have} marked v1, needs {want}')
        for t in r.get('towns', []):
            if not 2 <= len(t.get('keepers', [])) <= 3: bad.append(f'{s}: {t.get("name")} needs 2 or 3 keepers')
            for kp in t.get('keepers', []):
                for f in ('name', 'role', 'wants', 'secret', 'says'):
                    if not kp.get(f): bad.append(f'{s}: keeper {kp.get("name")!r} missing {f}')
            for f in ('quiet', 'dilapidated', 'ruin', 'gone'):
                if not t.get('fade', {}).get(f): bad.append(f'{s}: {t.get("name")} fade missing {f}')
    return bad

def j(x): return ', '.join(x) if isinstance(x, list) else str(x)
def cell(x): return j(x).replace('|', '/').replace('\n', ' ')
def star(p): return p['name'] + (' (v1)' if p.get('v1') else '')

def render():
    tot = {k: 0 for k in KINDS}
    for i, (s, r) in enumerate(load().items(), 1):
        o = [f"# {r['name']}\n", '<!-- Written by tools/world.py from data/' + s + '.json. Edit the data, not this file. -->\n', r['summary'] + '\n']
        for k, h in (('approach', 'Arriving'), ('layout', 'The lie of the land'), ('history', 'History'), ('forgetting', 'The forgetting here')): o.append(f'**{h}.** {j(r[k])}\n')
        o.append('| | |\n|---|---|\n' + '\n'.join(f'| {h} | {cell(r[k])} |' for k, h in (('dangers', 'Dangers'), ('animals', 'Animals'), ('goods', 'Goods'), ('weather', 'Weather'), ('palette', 'Palette'), ('music', 'Music'), ('phrases', 'Things people say'))) + '\n')
        o.append('## Towns\n')
        for t in r['towns']:
            o.append(f"### {star(t)}\n\n{t['pitch']}\n\n**Layout.** {j(t['layout'])}\n\n**Services.** {j(t['services'])}\n\n**Keepers**\n")
            o += [f"- **{k['name']}**, {k['role']}. Wants: {k['wants']} Secret: {k['secret']} Says: \"{k['says']}\"" for k in t['keepers']]
            o.append(f"\n**Others.** {j(t['people'])}\n\n| Stage | What you see |\n|---|---|\n" + '\n'.join(f'| {f.title()} | {cell(t["fade"][f])} |' for f in ('quiet', 'dilapidated', 'ruin', 'gone')) + f"\n\n**Bringing it back.** {j(t['revive'])}\n\n**Connects to.** {j(t['connects'])}\n")
        o.append('## Landmarks\n')
        for p in r['landmarks']: o.append(f"### {star(p)}\n\n{p['see']}\n\n- **Question:** {p['question']}\n- **Answer:** {p['answer']}\n- **Connects to:** {j(p['connects'])}\n")
        o.append('## Stops\n\n| Place | What you see | The question | What you can do | Connects to |\n|---|---|---|---|---|')
        o += [f"| **{star(p)}** | {cell(p['see'])} | {cell(p['question'])} | {cell(p['do'])} | {cell(p['connects'])} |" for p in r['stops']]
        o.append('\n## Secrets\n\nNever marked on a map.\n\n| Secret | Where | Found by | The truth | Reward | Connects to |\n|---|---|---|---|---|---|')
        o += [f"| **{star(p)}** | {cell(p['where'])} | {cell(p['found_by'])} | {cell(p['truth'])} | {cell(p['reward'])} | {cell(p['connects'])} |" for p in r['secrets']]
        o.append('\n## Tall tales\n')
        for q in r['quests']: o.append(f"### {star(q)}\n\n{q['hook']}\n\n- **From:** {q['giver']}\n- **The turn:** {q['turn']}\n- **The choice:** {q['choice']}\n- **Lives it suits:** {j(q['lives'])}\n- **Places:** {j(q['places'])}\n- **Alone:** {j(q['solo'])}\n")
        (ROOT / f'docs/world/{s}.md').write_text('\n'.join(o))
        for k in KINDS: tot[k] += len(r[k])
    print(tot)

if __name__ == '__main__':
    if sys.argv[1:2] == ['render']: render()
    else:
        b = check(sys.argv[2] if len(sys.argv) > 2 else None)
        print('\n'.join(b[:80]) or 'ok'); print(len(b), 'problems'); sys.exit(bool(b))
