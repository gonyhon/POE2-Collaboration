# 트리 E3: E 가치표 + 트리 D의 앞 30점(1단계, 지금 찍혀 있을 가능성이 큰 노드)을 반드시 유지 → 리스펙 최소화
import sys,json; sys.path.insert(0,'.')
import pcst_e, pcst_def, pulp
from plan import name,N
od=json.load(open('order-lv90-d.json'))['order'][:30]
_orig_solve=pcst_e.solve
if __name__=='__main__':
    T=['Exposed to the Cosmos','Biting Frost','Inescapable Cold','Hoarfrost','Glaciation','Overexposure','Brain Freeze']
    s,sel,dm,dfv,nreg=pcst_e.solve(113,30,timelimit=int(sys.argv[1]),extra_must=tuple(['Deep Freeze','Shattering']+od),targets=T)
    D=[str(k) for k in json.load(open('final-lv90-d.json'))]
    print('E3: %s dmg %.1f def %.1f n=%d'%(s,dm,dfv,len(sel)-1))
    json.dump({'nodes':sel},open('final-lv90-e3.json','w'))
    nd=set(sel)-set(D); odd=set(D)-set(sel)
    print('added:',sorted(name(k) for k in nd if N[k].get('isNotable')),' removed:',sorted(name(k) for k in odd if N[k].get('isNotable')))
