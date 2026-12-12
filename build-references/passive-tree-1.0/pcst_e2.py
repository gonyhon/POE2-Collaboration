# 트리 E2: 원소 약화(저주)를 쓰는 경우. 관통은 저항을 0 아래로 못 내린다(PoB calcPenResist: max(저항-관통, 0)).
# 저주로 보스 저항이 0 아래가 되면 관통 노드는 거의 무의미 → 관통 가치를 낮춰 다시 푼다.
import sys,json; sys.path.insert(0,'.')
import pcst_e, pcst, pcst_def
pcst.VAL.update({'Exposed to the Cosmos':2,'Glaciation':4})
pcst.SMALL=[(p,(0.4 if p.startswith('Cold Penetration') else v)) for p,v in pcst.SMALL]
if __name__=='__main__':
    T=['Exposed to the Cosmos','Biting Frost','Inescapable Cold','Hoarfrost','Glaciation','Overexposure','Brain Freeze']
    D=[str(k) for k in json.load(open('final-lv90-d.json'))]
    print('D (E2 values): dmg %.1f def %.1f'%(sum(pcst_def.dmgval(v) for v in D),sum(pcst_def.defval(v) for v in D)),flush=True)
    s,sel,dm,dfv,nreg=pcst_e.solve(113,30,timelimit=int(sys.argv[1]),extra_must=('Deep Freeze','Shattering','Paralysed in Fear','Concussive Attack'),targets=T)
    print('E2: %s dmg %.1f def %.1f n=%d region=%d'%(s,dm,dfv,len(sel)-1,nreg))
    json.dump({'nodes':sel},open('final-lv90-e2.json','w'))
    from plan import name,N
    nd=set(sel)-set(D); od=set(D)-set(sel)
    print('added:',sorted(name(k) for k in nd if N[k].get('isNotable')),' removed:',sorted(name(k) for k in od if N[k].get('isNotable')))
