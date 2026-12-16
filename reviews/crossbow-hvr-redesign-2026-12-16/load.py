import lupa, json, sys
from lupa import LuaRuntime
lua=LuaRuntime(unpack_returned_tuples=True)
lua.execute('''
SkillType=setmetatable({}, {__index=function(t,k) return k end})
ModFlag=setmetatable({}, {__index=function(t,k) return k end})
KeywordFlag=setmetatable({}, {__index=function(t,k) return k end})
function mod(...) return {"mod",...} end
function flag(...) return {"flag",...} end
function skill(...) return {"skill",...} end
function div(...) return {"div",...} end
bit={band=function(a,b) return 0 end,bor=function(a,b) return 0 end}
''')
def tolist(t):
    return [t[k] for k in sorted(t.keys())] if t else []
out={}
for f in ['act_dex','act_int','act_str','other','sup_dex','sup_int','sup_str','minion']:
    lua.execute('skills={}; local f=loadfile("/tmp/pob/src/Data/Skills/%s.lua"); setfenv(f, setmetatable({skills=skills}, {__index=_G})); f()' % f) if False else None
    code=open('/tmp/pob/src/Data/Skills/%s.lua'%f,encoding='utf-8').read()
    lua.execute('skills={}')
    try:
        fn=lua.eval('function(c) local f=assert(load(c)); return f() end')(code)
        fn(lua.globals().skills, lua.globals().mod, lua.globals().flag, lua.globals().skill)
    except Exception as e:
        print('ERR',f,e); continue
    sk=lua.globals().skills
    for k in sk.keys():
        s=sk[k]
        d=dict(file=f,name=s.name,desc=s.description,support=bool(s.support),
          types=[x for x in (s.skillTypes.keys() if s.skillTypes else [])],
          weap=[x for x in (s.weaponTypes.keys() if s.weaponTypes else [])],
          req=tolist(s.requireSkillTypes) if s.requireSkillTypes else [],
          exc=tolist(s.excludeSkillTypes) if s.excludeSkillTypes else [],
          cast=s.castTime, qual=[ [q[1],q[2]] for q in tolist(s.qualityStats)] if s.qualityStats else [],
          levels={})
        if s.levels:
            for L in (1,10,20):
                lv=s.levels[L]
                if lv: d['levels'][L]={kk:lv[kk] for kk in lv.keys() if not isinstance(lv[kk],(type(lua.table())))}
        ss=[]
        if s.statSets:
            for i in sorted(s.statSets.keys()):
                st=s.statSets[i]
                e=dict(label=st.label,baseEff=st.baseEffectiveness,incEff=st.incrementalEffectiveness,dmgEff=st.damageIncrementalEffectiveness,
                  flags=list(st.baseFlags.keys()) if st.baseFlags else [],
                  const=[[c[1],c[2]] for c in tolist(st.constantStats)] if st.constantStats else [],
                  stats=tolist(st.stats) if st.stats else [],lv={})
                if st.levels:
                    for L in (1,20):
                        lv=st.levels[L]
                        if lv:
                            e['lv'][L]=dict(vals=[lv[j] for j in range(1,len(e['stats'])+1) if lv[j] is not None], bm=lv.baseMultiplier, crit=lv.critChance if hasattr(lv,'critChance') else None)
                            for kk in ('critChance','baseMultiplier','damageEffectiveness','cooldown','attackTime','storedUses','duration'):
                                if lv[kk] is not None: e['lv'][L][kk]=lv[kk]
                ss.append(e)
        d['sets']=ss
        out[k]=d
json.dump(out,open('/tmp/xbs/skills.json','w'),indent=0,default=str)
print(len(out))
