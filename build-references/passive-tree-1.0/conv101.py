# PoB-PoE2 dev TreeData/1_0/tree.json(1.0.1 실서버 반영) → 기존 data-1.0.0-preview.json 형식으로 변환 (2026-12-24)
import json,collections
t=json.load(open('/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/TreeData/1_0/tree.json'))
asc={}
for c in t['classes']:
    for i,a in enumerate(c.get('ascendancies',[]),1): asc[a.get('id') or a.get('name')]=f"{c['name']}{i}"
order=['Marauder','Witch','Ranger','Duelist','Shadow','Templar','Warrior','Sorceress','Huntress','Mercenary','Monk','Druid']
N={}
for k,v in t['nodes'].items():
    if k=='root' or 'skill' not in v: continue
    n={'skill':v['skill'],'name':v.get('name'),'stats':v.get('stats',[]),'group':v.get('group'),'orbit':v.get('orbit'),'orbitIndex':v.get('orbitIndex')}
    for f in ('isNotable','isKeystone','isJewelSocket'):
        if v.get(f): n[f]=True
    if v.get('isAttribute'): n['isGenericAttribute']=True
    if v.get('ascendancyName'): n['ascendancyId']=asc.get(v['ascendancyName'],v['ascendancyName'])
    if v.get('classesStart'): n['classStartIndex']=[order.index(c) for c in v['classesStart'] if c in order]
    uc=v.get('unlockConstraint')
    if uc:
        uc=dict(uc)
        if uc.get('ascendancy'): uc['ascendancy']=asc.get(uc['ascendancy'],uc['ascendancy'])
        n['unlockConstraint']=uc
    op=v.get('options'); op=op.get('Shadow') if isinstance(op,dict) else None
    if op:
        for f in ('name','stats'):
            if f in op: n[f]=op[f]
        if 'isNotable' in op: n['isNotable']=op['isNotable']
    n['out']=[str(c['id']) for c in v.get('connections',[])]
    N[str(v['skill'])]=n
inn=collections.defaultdict(list)
for k,n in N.items():
    for o in n['out']: inn[o].append(k)
for k,n in N.items(): n['in']=inn.get(k,[])
cls=[{'name':c} for c in order]
json.dump({'nodes':N,'classes':cls,'skillOverrides':{},'tree':'1.0.1-pob-dev-20261224'},open('data-1.0.1-pob.json','w'))
print(len(N))
