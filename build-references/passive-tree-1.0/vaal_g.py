import urllib.parse,base64,json,sys
sys.path.insert(0,'.')
from plan import N
def dec(p):
    b=base64.urlsafe_b64decode(p+'='*(-len(p)%4)); out=[];cur=0;i=0
    while i<len(b):
        v=0;sh=0
        while True:
            c=b[i];i+=1;v|=(c&0x7f)<<sh;sh+=7
            if c<0x80:break
        cur+=v;out.append(cur)
    return out
def enc(ids):
    prev=0;bb=bytearray()
    for x in sorted(ids):
        v=x-prev;prev=x
        while True:
            c=v&0x7f;v>>=7
            if v: bb.append(c|0x80)
            else: bb.append(c);break
    return base64.urlsafe_b64encode(bytes(bb)).decode().rstrip('=')
s=open('vaal-link-lv90-f.txt').read().strip()
q=urllib.parse.parse_qs(urllib.parse.urlparse(s).query)
stages=[urllib.parse.parse_qs(x) for x in q['s'][:-1]]
asc=[[i for i in dec(st['p'][0]) if N.get(str(i),{}).get('ascendancyId')] for st in stages]+[[i for i in dec(q['p'][0]) if N.get(str(i),{}).get('ascendancyId')]]
O=json.load(open('order-lv90-g.json')); pts=O['order']; amap=O['attr']; code={'S':'1','D':'2','I':'3'}
cuts=[(30,'1단계 (30점)'),(69,'2단계 (69점, 약 Lv54)'),(96,'3단계 (96점, 화염층 노드 포함)'),(107,'4단계 (107점)'),(113,'완성 Lv90 G: 혼합안 보수 (113점)')]
def part(n,a):
    ids=sorted([int(k) for k in pts[:n]]+a)
    at=''.join(code[amap[str(i)]] for i in ids if str(i) in amap)
    return enc(ids),at
sp=[]
for (n,t),a in zip(cuts[:-1],asc[:-1]):
    p,at=part(n,a)
    sp.append(urllib.parse.urlencode({'n':t,'cls':'shadow','asc':'Shadow2','p':p,'a':at}))
p,at=part(113,asc[-1])
url='https://vaal.tools/passive-tree/?'+urllib.parse.urlencode({'cls':'shadow','asc':'Shadow2','p':p,'a':at})
url+=''.join('&s='+urllib.parse.quote_plus(x) for x in sp)+'&s='+urllib.parse.quote_plus('n='+cuts[-1][1])+'&si=4'
open('vaal-link-lv90-g.txt','w').write(url+'\n')
print(len(url), [len(a) for a in asc])
# round-trip check
q2=urllib.parse.parse_qs(urllib.parse.urlparse(url).query)
print(len(dec(q2['p'][0])), len(q2['s']))
