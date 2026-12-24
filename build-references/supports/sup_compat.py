import re,json,sys
base='/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src/Data/Skills/'
def blocks(fn):
    t=open(base+fn).read()
    parts=re.split(r'\nskills\["',t)
    for p in parts[1:]:
        key=p.split('"')[0]
        yield key,p
def types(expr):
    return re.findall(r'SkillType\.(\w+)',expr)
def match(tokens,st):
    stack=[]
    for x in tokens:
        if x=='OR': b=stack.pop(); stack[-1]=stack[-1] or b
        elif x=='AND': b=stack.pop(); stack[-1]=stack[-1] and b
        elif x=='NOT': stack[-1]=not stack[-1]
        else: stack.append(x in st)
    return any(stack)
throw=set("ThrowsTrap Hazard Attack Duration TriggersOtherSkill Limit Cooldown UsableWhileMoving".split())
trig=set("TriggeredByTrap Attack Hit Area Duration Triggerable Triggered InbuiltTrigger Wind CreatesGroundEffect SkillConsumesFreeze Projectile ProjectilesNotFromUser".split())
out=[]
for fn in ['sup_str.lua','sup_dex.lua','sup_int.lua','other.lua']:
    for k,p in blocks(fn):
        if 'support = true' not in p[:3000]: continue
        name=re.search(r'name = "([^"]+)"',p).group(1)
        d=re.search(r'description = "([^"]*)"',p); d=d.group(1) if d else ''
        rq=re.search(r'requireSkillTypes = \{([^}]*)\}',p); rq=types(rq.group(1)) if rq else []
        ex=re.search(r'excludeSkillTypes = \{([^}]*)\}',p); ex=types(ex.group(1)) if ex else []
        hidden='hidden = true' in p[:2000]
        cs=re.findall(r'\{ "([^"]+)", (-?[\d.]+) \}',p.split('levels = {')[0] if False else p)
        st=re.search(r'\n\t\t\tstats = \{([^}]*)\}',p); st=re.findall(r'"([^"]+)"',st.group(1)) if st else []
        res={}
        for nm,S in (('throw',throw),('trig',trig)):
            ok=(not rq or match(rq,S)) and not (ex and match(ex,S))
            res[nm]=ok
        out.append(dict(key=k,file=fn,name=name,desc=d,req=rq,exc=ex,hidden=hidden,throw=res['throw'],trig=res['trig'],consts=cs[:12],stats=st[:10]))
json.dump(out,open('/home/claude/work/supports.json','w'),ensure_ascii=False,indent=1)
print(len(out), sum(o['trig'] for o in out), sum(o['throw'] and not o['trig'] for o in out))
