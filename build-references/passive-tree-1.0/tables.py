import json,re,sys; sys.path.insert(0,'.'); TAG=sys.argv[1]
from plan import *
K=json.load(open('ko-names-0.5-by-stringid.json'))
rows=json.load(open('rows-%s.json'%TAG)); O=json.load(open('order-%s.json'%TAG))
lv={}
for line in open('shadow-trap-levelup-order.md'):
    m=re.match(r'\| (\d+) \| (\d+) \|',line)
    if m: lv[int(m.group(1))]=int(m.group(2))
FIX={"Ossification":"골화","Guardian of the Wilds":"야생의 수호자","Harbinger of Disaster":"재난의 선구자"}
def ko(k): return FIX.get(name(k)) or K.get(k) or ''
amap=O['attr']; pts=O['order']
def stage(a): return '1단계' if a<=30 else '2단계' if a<=60 else '3단계' if a<=85 else '4단계' if a<=100 else '5단계'
out=['| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |','|---|---|---|---|---|---|']
mob=['| 포인트 | 레벨(추정) | 노터블 |','| --- | --- | --- |']
for a,b,en,old,path,st,orc in rows:
    seg=pts[a-1:b]; pp=[]
    for k in seg[:-1]:
        nm=name(k)
        if N[k].get('isNotable'): nm='**%s**(%s)'%(nm,ko(k))
        if N[k].get('isGenericAttribute'): nm='속성(%s)'%{'S':'힘','D':'민','I':'지'}[amap[k]]
        if pp and pp[-1][0]==nm: pp[-1][1]+=1
        else: pp.append([nm,1])
    ps=' → '.join(f'{n}×{c}' if c>1 else n for n,c in pp)
    tag=' (오라클)' if orc else ''
    l1=lv.get(a,90); l2=lv.get(b,90)
    isn=N[seg[-1]].get('isNotable') or N[seg[-1]].get('isKeystone')
    out.append(f'| {stage(a)} | {a}–{b} | {l1}–{l2} | {"**"+en+"**" if isn else en}{tag} | {ko(seg[-1])} | {(ps+" → ") if ps else ""}{en} |')
    if isn:
        inner=[ko(k) for k in seg[:-1] if N[k].get('isNotable')]
        mob.append(f'| {a}–{b} | {l1}–{l2} | {ko(seg[-1])}{tag}{" (경로에 "+", ".join(inner)+")" if inner else ""} |')
mob.append(sys.argv[2] if len(sys.argv)>2 else '')
open('levelup_%s.md'%TAG,'w').write('\n'.join(out)+'\n'); open('mobile_%s.md'%TAG,'w').write('\n'.join(mob)+'\n')
print('\n'.join(mob))
