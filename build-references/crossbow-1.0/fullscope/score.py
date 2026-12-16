import json,re,collections,sys
d=json.load(open('tree10.json')); N={int(k):v for k,v in d['nodes'].items()}
D={c:{int(k):v for k,v in dd.items()} for c,dd in json.load(open('dist.json')).items()}
def ok(v): return not v.get('ascendancyName') and not v.get('isMastery') and not v.get('isAscendancyStart')
adj=collections.defaultdict(set)
for k,v in N.items():
    if not ok(v): continue
    for c in v.get('connections',[]) or []:
        o=c['id']
        if o in N and ok(N[o]): adj[k].add(o); adj[o].add(k)
STARTS={'Ranger':50459,'Duelist':50986,'Shadow':44683,'Templar':61525,'Witch':54447,'Warrior':47175}
SN=set(STARTS.values())
# engine profiles: element weights for hit damage, flags
ENG={
 'frag':  dict(el={'cold':1.0},area=1,proj=1,near=0.8,far=0.0,speed=0.6,grenade=0,dot=0),
 'plasma':dict(el={'lightning':0.8,'physical':0.2},area=0.2,proj=1,near=0.1,far=0.8,speed=1.0,grenade=0,dot=0),
 'storm': dict(el={'lightning':1.0},area=1,proj=1,near=0.2,far=0.5,speed=1.0,grenade=0,dot=0),
 'hv':    dict(el={'physical':1.0},area=0,proj=1,near=0.3,far=0.5,speed=1.0,grenade=0,dot=0),
 'rapid': dict(el={'fire':0.6,'physical':0.4},area=0,proj=1,near=0.3,far=0.5,speed=1.0,grenade=0,dot=0),
 'gren':  dict(el={'fire':0.8,'physical':0.2},area=1,proj=0.5,near=0.0,far=0.0,speed=0.0,grenade=1,dot=0),
 'hail':  dict(el={'cold':0.8,'physical':0.2},area=1,proj=0.5,near=0.0,far=0.0,speed=0.3,grenade=0,dot=0),
}
NUM=r'([\d.]+)'
def line_val(line,E):
    l=line
    m=re.match(r'^'+NUM+r'% increased (.*)$',l)
    if m:
        x=float(m.group(1)); t=m.group(2)
        if re.search(r'minion|spell|melee|totem|mace|sword|axe|dagger|quarterstav|quarterstaff|flail|spear|claw|bows?\b|unarmed|warcr|herald|offering|companion|thorns|shield|block|curse|aura|invocation|remnant|banner|storm|bell|shapeshift|plant|trap|hazard|shade|buried|ambush|dual wield|one handed|two handed|fissure|parry|recoup|while moving|surrounded|bleeding enem|maimed|low life|undead|dazed|blinded|frenzy|endurance|power charge|boosted|empowered|opening blow|leeching|allies|mark skill',t,re.I): return {}
        out={}
        dm={'Damage':1,'Attack Damage':1,'Damage with Hits':1,'Damage with Crossbows':1,'Attack Damage against Rare or Unique Enemies':1,'Damage with Hits against Rare and Unique Enemies':1}
        if t in dm: out['dmg']=x
        elif t=='Projectile Damage': out['dmg']=x*E['proj']
        elif t in('Attack Area Damage','Area Damage'): out['dmg']=x*E['area']
        elif t=='Grenade Damage': out['dmg']=x*E['grenade']
        elif t in ('Elemental Damage','Elemental Damage with Attacks'):
            out['dmg']=x*sum(w for e,w in E['el'].items() if e!='physical')
        elif re.match(r'(Attack )?(Cold|Lightning|Fire|Physical|Chaos) Damage$',t):
            e=re.match(r'(?:Attack )?(\w+) Damage',t).group(1).lower(); out['dmg']=x*E['el'].get(e,0)
        elif t in ('Attack Speed','Skill Speed','Attack Speed while a Rare or Unique Enemy is in your Presence'): out['spd']=x*E['speed']
        elif t=='Attack and Cast Speed with Lightning Skills': out['spd']=x*E['speed']*(1 if 'lightning' in E['el'] else 0)
        elif t=='Attack and Cast Speed with Elemental Skills': out['spd']=x*E['speed']*(1 if set(E['el'])-{'physical'} else 0)
        elif t in ('Critical Hit Chance',): out['cc']=x
        elif re.match(r'Critical Damage Bonus( for Attack Damage| with Crossbows)?$',t): out['cd']=x
        elif t in('Critical Damage Bonus against Unique Enemies',): out['cd']=x
        elif t=='Exposure Effect': out['exp']=x
        elif re.match(r'Damage against Enemies with Fully Broken Armour',t): out['dmg']=x*(1 if 'physical' in E['el'] and E['el']['physical']>0.5 else 0.3)
        elif re.match(r'Damage (with Hits )?against (Immobilised|Pinned) Enemies',t): out['dmg']=x*0.3
        elif re.match(r'Damage with Hits against Enemies affected by Elemental Ailments',t): out['dmg']=x*0.5
        elif t=='Ballista damage': pass
        return out
    m=re.match(r'^Projectiles deal '+NUM+r'% increased Damage with Hits against Enemies (further than|within) ',l)
    if m: return {'dmg':float(m.group(1))*(E['far'] if m.group(2)=='further than' else E['near'])}
    m=re.match(r'^Damage Penetrates '+NUM+r'% (Cold|Lightning|Fire) Resistance',l)
    if m: return {'pen':float(m.group(1))*E['el'].get(m.group(2).lower(),0)}
    m=re.match(r'^Damage Penetrates '+NUM+r'% of Enemy Elemental Resistances$',l)
    if m: return {'pen':float(m.group(1))*sum(w for e,w in E['el'].items() if e!='physical')}
    m=re.match(r'^Gain '+NUM+r'% of Damage as Extra (\w+) Damage$',l)
    if m: return {'gain':float(m.group(1))}
    m=re.match(r'^Projectiles have '+NUM+r'% increased Critical Damage Bonus against Enemies (further than|within)',l)
    if m: return {'cd':float(m.group(1))*(E['far'] if m.group(2)=='further than' else E['near'])}
    m=re.match(r'^'+NUM+r'% increased Damage with Crossbows for each type of Ammunition',l)
    if m: return {'dmg':float(m.group(1))*2}
    return {}
def node_val(k,E):
    tot=collections.Counter()
    for s in N[k].get('stats',[]) or []:
        for line in s.split('\n'):
            for a,b in line_val(line.strip(),E).items(): tot[a]+=b
    return tot
def worth(c,crit):
    # convert components to a scalar for greedy (inc% equivalents)
    w=c['dmg']+c['spd']+c['gain']*2+c['pen']*1.5+c['exp']*0.3
    if crit: w+=c['cc']*0.5+c['cd']*0.6
    return w
def greedy(cls,eng,budget,crit=False):
    E=ENG[eng]; vals={k:node_val(k,E) for k in N if ok(N[k])}
    tree={STARTS[cls]}; spent=0; picked=[]
    while spent<budget:
        # multi-source BFS from tree
        dist={t:0 for t in tree}; prev={t:None for t in tree}; q=collections.deque(tree)
        while q:
            u=q.popleft()
            if dist[u]>=12: continue
            for w in adj[u]:
                if w in dist or (w in SN and w not in tree): continue
                dist[w]=dist[u]+1; prev[w]=u; q.append(w)
        best=None
        for k,dk in dist.items():
            if dk==0 or dk>budget-spent: continue
            if not (N[k].get('isNotable') or N[k].get('isKeystone') or worth(vals[k],crit)>0): continue
            # path value
            v=0; p=k; path=[]
            while dist[p]>0: path.append(p); v+=worth(vals[p],crit); p=prev[p]
            r=v/dk
            if best is None or r>best[0]: best=(r,k,path)
        if not best or best[0]<=0: break
        for p in best[2]: tree.add(p)
        spent+=len(best[2]); picked.append(best[1])
    tot=collections.Counter()
    for t in tree:
        for a,b in vals.get(t,{}).items(): tot[a]+=b
    return tot,spent,[N[p].get('name') for p in picked if N[p].get('isNotable') or N[p].get('isKeystone')]
if __name__=='__main__':
    budget=int(sys.argv[1]) if len(sys.argv)>1 else 60
    res={}
    for eng in ENG:
        for cls in STARTS:
            for crit in (False,True):
                tot,sp,pk=greedy(cls,eng,budget,crit)
                res[f'{eng}|{cls}|{int(crit)}']=dict(tot=dict(tot),spent=sp,picks=pk)
                print(eng,cls,'crit' if crit else '-', {k:round(v) for k,v in tot.items()}, sp, '|', ', '.join(pk[:12]))
    json.dump(res,open(f'greedy{budget}.json','w'),ensure_ascii=False)
