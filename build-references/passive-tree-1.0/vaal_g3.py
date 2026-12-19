# G3 vaal.tools 링크 (2026-12-19): G2 최종 + 변경. 새 속성 노드는 지능(얼음의 심장 19레벨 지능 147)
import urllib.parse,json,sys
sys.path.insert(0,'.')
from vaal_g2 import dec,enc,asc
from plan import N,START
O=json.load(open('order-lv90-g2.json')); amap=dict(O['attr']); code={'S':'1','D':'2','I':'3'}
out={}
for B,f in [(113,'final-g3-b113-d31-frz2.json'),(123,'final-g3-b123-d40-frz2.json')]:
    S=[k for k in map(str,json.load(open(f))) if k!=START]
    am={k:amap.get(k,'I') for k in S if N[k].get('isGenericAttribute')}
    ids=sorted([int(k) for k in S]+asc[-1])
    at=''.join(code[am[str(i)]] for i in ids if str(i) in am)
    url='https://vaal.tools/passive-tree/?'+urllib.parse.urlencode({'cls':'shadow','asc':'Shadow2','p':enc(ids),'a':at})
    q=urllib.parse.parse_qs(urllib.parse.urlparse(url).query); assert sorted(dec(q['p'][0]))==ids
    c={x:list(am.values()).count(x) for x in 'SDI'}
    print(B,len(S),'attr',c,len(url)); out[B]=url
    open(f'vaal-link-g3-{B}.txt','w').write(url+'\n')
