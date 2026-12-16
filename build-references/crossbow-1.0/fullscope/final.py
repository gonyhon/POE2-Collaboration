import json
G=json.load(open('greedy60.json'))
# class start for each ascendancy
ASC_START={'Gemling':'Duelist','Witchhunter':'Duelist','Tactician':'Duelist','MaA':'Duelist','Deadeye':'Ranger','Amazon':'Ranger','Invoker':'Shadow','Assassin':'Shadow','Warbringer':'Warrior','None':'Duelist'}
treeeng={'frag':'frag','plasma':'plasma','storm':'storm','rapid':'rapid'}
def tree_inc(eng,start):
    t=G[f'{treeeng[eng]}|{start}|0']['tot']
    return t.get('dmg',0)+t.get('spd',0)+2*t.get('gain',0)
# base W/s at L20, no supports (from earlier model), and support multiplier (5 slots)
BASE={'frag':(18.6,'빙결 4초 간격, 볼트별 소모'),'plasma':(12.9,'한 발'),'storm':(12.0,'박힌 볼트 43%~100% 중간값'),'rapid':(8.3,'명중만(점화 제외)')}
SUP={'frag':(2.76,'원소 집중·원소 무장 II·집중된 범위·보라나의 공성·근접 전투 II(폭발), 영구 결빙 쪽은 빙결 보조'),
     'plasma':(3.4,'버전(Burgeon) II·원소 집중·원소 무장 II·장거리(Longshot) II·과집중(Overchannel)'),
     'storm':(3.77,'원소 집중·원소 무장 II·집중된 범위·보라나의 공성·장거리 II + 신속 장전(Rapid Clip)'),
     'rapid':(4.98,'새 탄창(Fresh Clip)·신속 장전(Rapid Clip)·장거리 II·무거운 투사체 II·원소 무장 II')}
# ascendancy multipliers per engine: (conservative, optimistic)
A={
 'Gemling':   {'frag':(1.25,1.28),'plasma':(1.6,3.8),'storm':(1.28,1.35),'rapid':(1.35,1.43)},
 'Deadeye':   {'frag':(1.0,1.05),'plasma':(1.2,2.4),'storm':(1.2,1.33),'rapid':(1.6,2.18)},
 'MaA':       {'frag':(1.23,1.35),'plasma':(1.3,2.1),'storm':(1.0,1.0),'rapid':(1.05,1.1)},
 'Witchhunter':{'frag':(1.25,1.34),'plasma':(1.25,1.34),'storm':(1.25,1.34),'rapid':(1.25,1.34)},
 'Amazon':    {'frag':(1.25,1.75),'plasma':(1.25,1.75),'storm':(1.25,1.75),'rapid':(1.25,1.75)},
 'Invoker':   {'frag':(1.15,1.15),'plasma':(1.12,1.12),'storm':(1.15,1.15),'rapid':(1.09,1.09)},
 'Assassin':  {'frag':(1.15,1.15),'plasma':(1.15,1.15),'storm':(1.15,1.15),'rapid':(1.15,1.15)},
 'Tactician': {'frag':(1.0,1.15),'plasma':(1.0,1.0),'storm':(1.0,1.0),'rapid':(1.0,1.0)},
}
# crit option multiplier (needs gear): conservative/optimistic
CRIT={'Gemling':(1.25,1.45),'Deadeye':(1.5,1.7),'MaA':(1.2,1.3),'Witchhunter':(1.2,1.3),'Amazon':(1.4,1.85),'Invoker':(1.35,1.7),'Assassin':(1.3,1.45),'Tactician':(1.2,1.3)}
rows=[]
ref=1+5.0
for eng,(b,_) in BASE.items():
    for asc,m in A.items():
        st=ASC_START[asc]; T=(1+tree_inc(eng,st)/100)/ref
        lo=b*SUP[eng][0]*m[eng][0]*T; hi=b*SUP[eng][0]*m[eng][1]*T
        rows.append((hi,lo,eng,asc,st,round(T,2),CRIT[asc]))
rows.sort(key=lambda r:-(r[0]*r[1])**0.5)
for hi,lo,eng,asc,st,T,c in rows:
    print(f"{eng:6} {asc:11} {st:7} T={T:4}  {lo:5.0f}~{hi:5.0f}  | +치명 {lo*c[0]:5.0f}~{hi*c[1]:5.0f}")
