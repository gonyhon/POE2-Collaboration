# 연결 요소 전수 탐색 (2026-12-30). PoB dev 데이터: 젬, 고유, 트리(일반·전직)
import re,glob,json,collections
P='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/'
K={'minion':r'minion|summon|reviv|undead|skeleton|zombie|spectre|companion|bone construct',
   'corpse':r'corpse',
   'explode':r'explo|detonat',
   'sacrifice':r'sacrific|offering|consume',
   'death':r"\bdies\b|\bdie\b|on death|killed|\bslain\b|when .* dies",
   'ignite':r'ignit|burning|flammab|fire exposure'}
def tags(t):
    t=t.lower(); return [k for k,r in K.items() if re.search(r,t)]
out=collections.defaultdict(list)
# gems
gems=open(P+'Data/Gems.lua',encoding='utf-8').read()
gname={}
for m in re.finditer(r'\["Metadata/Items/Gems/[^"]+"\] = \{(.*?)\n\t\},',gems,re.S):
    b=m.group(1); gid=re.search(r'grantedEffectId = "([^"]+)"',b); n=re.search(r'\n\t\tname = "([^"]+)"',b); t=re.search(r'Tier = (\d+)',b)
    if gid and n: gname[gid.group(1)]=(n.group(1),int(t.group(1)) if t else 0,'Support' in b and 'gemType = "Support"' in b)
for f in glob.glob(P+'Data/Skills/*.lua'):
    s=open(f,encoding='utf-8').read()
    for m in re.finditer(r'skills\["([^"]+)"\] = \{(.*?)\n\}',s,re.S):
        sid,b=m.group(1),m.group(2)
        d=re.search(r'description = "([^"]*)"',b); nm=re.search(r'\n\tname = "([^"]+)"',b)
        txt=(d.group(1) if d else '')
        stats=' '.join(re.findall(r'"([a-z0-9_+%]+)"',b))
        tg=tags(txt+' '+stats.replace('_',' '))
        if not tg: continue
        g=gname.get(sid)
        kind='support' if (g and g[2]) or 'support = true' in b else ('active' if g else 'granted/other')
        if 'minion.lua' in f or 'spectre.lua' in f: kind='minion-skill'
        out['skill:'+kind].append(dict(id=sid,name=(g[0] if g else (nm.group(1) if nm else sid)),tier=(g[1] if g else None),tags=tg,desc=txt[:300]))
# uniques
for f in glob.glob(P+'Data/Uniques/*.lua'):
    s=open(f,encoding='utf-8').read()
    for blk in re.findall(r'\[\[(.*?)\]\]',s,re.S):
        lines=[l.strip() for l in blk.strip().split('\n') if l.strip()]
        if not lines: continue
        tg=tags(' '.join(lines[2:]))
        if tg: out['unique:'+f.split('/')[-1][:-4]].append(dict(name=lines[0],base=lines[1] if len(lines)>1 else '',tags=tg,mods=[l for l in lines[2:] if tags(l)][:6]))
# tree
s=open(P+'TreeData/1_0/tree.lua',encoding='utf-8').read()
for m in re.finditer(r'\n\t\t\[(\d+)\]=\{(.*?)\n\t\t\}',s,re.S):
    b=m.group(2); n=re.search(r'\n\t\t\tname="([^"]+)"',b); st=re.search(r'\n\t\t\tstats=\{(.*?)\n\t\t\t\}',b,re.S)
    if not n or not st: continue
    stats=re.findall(r'"([^"]+)"',st.group(1)); tg=tags(' '.join(stats))
    if not tg: continue
    asc=re.search(r'ascendancyName="([^"]+)"',b)
    typ='keystone' if 'isKeystone=true' in b else 'notable' if 'isNotable=true' in b else 'small'
    cat='asc:'+asc.group(1) if asc else 'tree:'+typ
    out[cat].append(dict(id=int(m.group(1)),name=n.group(1),tags=tg,stats=stats[:5]))
json.dump(out,open('sweep.json','w'),ensure_ascii=False,indent=0)
for k in sorted(out): print(k,len(out[k]))
