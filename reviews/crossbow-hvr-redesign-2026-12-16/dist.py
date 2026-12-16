from bfs import *
names=["Power Shots","Reusable Ammunition","Full Salvo","Rapid Reload","Efficient Loading","Specialised Shots","Heavy Ammunition","Multi Shot","Pile On","Tempered Mind","Material Solidification","Stand and Deliver","Run and Gun","Passthrough Rounds","Heavy Frost","Thin Ice","Rhythm of Ice","Ripping Blade","Trarthan Ingenuity","Grenadier","Precise Point","Deadly Force","Sundering","Concussive Attacks","Breakage","Shattering","Crushing Judgement","Armour Breaker","Endless Blizzard","Shatter Palm","Primal Rage","Overwhelm"]
S={'Ranger':50459,'Merc/Duel':50986,'Warrior':47175,'Monk/Shadow':44683}
tgt=collections.defaultdict(list)
for k,n in N.items():
    if n.get('name') in names and not n.get('ascendancyName') and (n.get('isNotable') or n.get('isKeystone')): tgt[n['name']].append(k)
D={s:bfs(v)[0] for s,v in S.items()}
print('%-26s'%'notable'+''.join('%12s'%s for s in S))
for nm in names:
    for k in tgt.get(nm,[]):
        print('%-26s'%(nm+' '+str(k))+''.join('%12s'%D[s].get(k,'-') for s in S), '|', '; '.join(N[k]['stats'])[:110])
