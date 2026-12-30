import json
S={
'osrsxp':('Old School RuneScape','https://oldschool.runescape.wiki/w/Experience'),'uoskill':('Ultima Online','https://www.uoguide.com/Skills'),
'eveskill':('EVE Online','https://wiki.eveuniversity.org/Skills'),'wowrest':('World of Warcraft','https://warcraft.wiki.gg/wiki/Rested'),
'gw2lvl':('Guild Wars 2','https://wiki.guildwars2.com/wiki/Dynamic_level_adjustment'),
'swg1':('Star Wars Galaxies','https://www.raphkoster.com/2015/04/21/designing-a-living-society-in-swg-part-one/'),
'swg2':('Star Wars Galaxies','https://www.raphkoster.com/2015/04/22/designing-a-living-society-in-swg-part-two/'),
'osrsdrop':('Old School RuneScape','https://oldschool.runescape.wiki/w/Drop_rate'),'wowbop':('World of Warcraft','https://warcraft.wiki.gg/wiki/Bind_on_Pickup'),
'wowlock':('World of Warcraft','https://warcraft.wiki.gg/wiki/Raid_lockout'),'osrstick':('Old School RuneScape','https://oldschool.runescape.wiki/w/Game_tick'),
'wowthreat':('World of Warcraft','https://warcraft.wiki.gg/wiki/Threat'),'osrsaggro':('Old School RuneScape','https://oldschool.runescape.wiki/w/Aggressiveness'),
'uomurder':('Ultima Online','https://www.uoguide.com/Murderer'),'bartlebook':('Richard Bartle','https://mud.co.uk/richard/DesigningVirtualWorlds.pdf'),
'osrsskull':('Old School RuneScape','https://oldschool.runescape.wiki/w/Skull_(status)'),'osrsdeath':('Old School RuneScape','https://oldschool.runescape.wiki/w/Death'),
'eveins':('EVE Online','https://wiki.eveuniversity.org/Insurance'),'osrsge':('Old School RuneScape','https://oldschool.runescape.wiki/w/Grand_Exchange'),
'gw2tp':('Guild Wars 2','https://wiki.guildwars2.com/wiki/Trading_Post'),'wowah':('World of Warcraft','https://warcraft.wiki.gg/wiki/Auction_House'),
'evetrade':('EVE Online','https://wiki.eveuniversity.org/Trading'),'osrstrade':('Old School RuneScape','https://oldschool.runescape.wiki/w/Trading'),
'evecon':('EVE Online','https://wiki.eveuniversity.org/Contracts'),'uovendor':('Ultima Online','https://www.uoguide.com/Vendor'),
'gw2gather':('Guild Wars 2','https://wiki.guildwars2.com/wiki/Gathering'),'wowprof':('World of Warcraft','https://warcraft.wiki.gg/wiki/Profession'),
'evebp':('EVE Online','https://wiki.eveuniversity.org/Blueprints'),'uotame':('Ultima Online','https://www.uoguide.com/Taming'),
'osrsrun':('Old School RuneScape','https://oldschool.runescape.wiki/w/Run_energy'),'gw2way':('Guild Wars 2','https://wiki.guildwars2.com/wiki/Waypoint'),
'gw2event':('Guild Wars 2','https://wiki.guildwars2.com/wiki/Dynamic_event'),'wowphase':('World of Warcraft','https://warcraft.wiki.gg/wiki/Phasing'),
'osrsclue':('Old School RuneScape','https://oldschool.runescape.wiki/w/Treasure_Trails'),'uomap':('Ultima Online','https://www.uoguide.com/Treasure_Maps'),
'osrsquest':('Old School RuneScape','https://oldschool.runescape.wiki/w/Quests'),'osrsslay':('Old School RuneScape','https://oldschool.runescape.wiki/w/Slayer'),
'osrsdiary':('Old School RuneScape','https://oldschool.runescape.wiki/w/Achievement_Diary'),'wowrep':('World of Warcraft','https://warcraft.wiki.gg/wiki/Reputation'),
'evesec':('EVE Online','https://wiki.eveuniversity.org/Security_status'),'uosteal':('Ultima Online','https://www.uoguide.com/Stealing'),
'uovirtue':('Ultima Online','https://www.uoguide.com/Virtues'),'wowlfg':('World of Warcraft','https://warcraft.wiki.gg/wiki/Dungeon_Finder'),
'osrsclan':('Old School RuneScape','https://oldschool.runescape.wiki/w/Clan'),'osrsgim':('Old School RuneScape','https://oldschool.runescape.wiki/w/Group_Ironman_Mode'),
'wowhood':('World of Warcraft','https://warcraft.wiki.gg/wiki/Neighborhood'),'wowhouse':('World of Warcraft','https://warcraft.wiki.gg/wiki/Housing'),
'osrshouse':('Old School RuneScape','https://oldschool.runescape.wiki/w/Construction'),'uodecay':('Ultima Online','https://www.uoguide.com/House_Decay'),
'osrsiron':('Old School RuneScape','https://oldschool.runescape.wiki/w/Ironman_Mode'),'osrsmem':('Old School RuneScape','https://oldschool.runescape.wiki/w/Membership'),
'wowtoken':('World of Warcraft','https://warcraft.wiki.gg/wiki/WoW_Token'),'osrsbond':('Old School RuneScape','https://oldschool.runescape.wiki/w/Old_school_bond'),
'osrspoll':('Old School RuneScape','https://oldschool.runescape.wiki/w/Polls'),'osrsrandom':('Old School RuneScape','https://oldschool.runescape.wiki/w/Random_events'),
'evetimer':('EVE Online','https://wiki.eveuniversity.org/Timers')}
T=[]
for l in open('tree.txt'):
    l=l.strip()
    if not l: continue
    k,r=l.split(' ',1); p=[x.strip() for x in r.split('|')]
    if k=='#': T.append(dict(n=p[0],why=p[1],risk=p[2],s=[]))
    elif k=='##': T[-1]['s'].append(dict(n=p[0],f=p[1],w=p[2],m=[]))
    elif k=='###': T[-1]['s'][-1]['m'].append(dict(n=p[0],d=[]))
    else:
        a=r.rsplit(' @',1); 
        if len(a)==2: assert a[1] in S,a
        T[-1]['s'][-1]['m'][-1]['d'].append(a)
c=[len(T),sum(len(t['s']) for t in T),sum(len(s['m']) for t in T for s in t['s']),sum(len(m['d']) for t in T for s in t['s'] for m in s['m'])]
src=sum(len(d)==2 for t in T for s in t['s'] for m in s['m'] for d in m['d'])
print(c,src,{f:sum(s['f']==f for t in T for s in t['s']) for f in 'FLA'})
h=open('page.html').read().replace('/*DATA*/','const S='+json.dumps(S)+';\nconst T='+json.dumps(T,separators=(',',':')).replace('{"n":','\n{"n":')+';')
for i,x in enumerate(c+[src]): h=h.replace('%%%d%%'%i,str(x))
open('index.html','w').write(h)
