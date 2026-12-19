import re,sys,json;sys.path.insert(0,'/home/claude/pobw');sys.path.insert(0,'/home/claude/poe2-collaboration/build-references/passive-tree-1.0')
import gen
from plan import N,START
x=open(gen.TREE+'shadow_trap_lv90_g2.xml').read()
s=re.findall(r'<Spec (.*?)</Spec>',x,re.S)[-1]
g2nodes=re.search(r'nodes="([^"]*)"',s).group(1).split(',')
asc=[n for n in g2nodes if N.get(n,{}).get('ascendancyName') or N.get(n,{}).get('ascendancyId')]
O=json.load(open(gen.TREE+'order-lv90-g2.json')); amap=O['attr']
def attrs(nodes):
    a={'S':[],'D':[],'I':[]}
    for k in nodes:
        if N.get(k,{}).get('isGenericAttribute'): a[amap.get(k,'I')].append(k)
    return (','.join(a['S']),','.join(a['D']),','.join(a['I']))
CUR=('Elemental Confluence','Concentrated Area','Cooldown Recovery II','Elemental Penetration')
DIA=('Elemental Confluence','Concentrated Area','Cooldown Recovery II',"Dialla's Desire")
def tree(f): return [k for k in map(str,json.load(open(gen.TREE+f))) if k!=START]
G2=[str(k) for k in O['order']]
# 결빙 경로만 뺀 G2: 61-63(빙결 축적 2 + 결빙)
G2nd=[k for i,k in enumerate(G2,1) if i not in (61,62,63)]
V={
 'A_G2':(G2,CUR,90),
 'B_G2_dialla':(G2,DIA,90),
 'C_G2_noDF':(G2nd,CUR,90),
 'D_G3boss113':(tree('final-g3-b113-d31-boss-nores.json'),CUR,90),
 'E_G3boss113_dialla':(tree('final-g3-b113-d31-boss-nores.json'),DIA,90),
 'F_G3boss123_lv100':(tree('final-g3-b123-d35-boss.json'),CUR,100),
 'G_G2_lv100_same113':(G2,CUR,100),
}
for k,(nodes,sup,lv) in V.items():
    open(f'/home/claude/pobw/{k}.xml','w').write(gen.build(nodes+asc,sup,k,level=lv,attr=attrs(nodes)))
print(','.join(f'/home/claude/pobw/{k}.xml' for k in V))
