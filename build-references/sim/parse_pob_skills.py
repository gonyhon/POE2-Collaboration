import re,json,sys,glob
out={}
for f in glob.glob('/tmp/pobchk/d/src/Data/Skills/*.lua'):
    src=open(f,encoding='utf-8').read()
    parts=re.split(r'\nskills\["([^"]+)"\] = \{',src)
    for i in range(1,len(parts),2):
        key=parts[i]; body=parts[i+1]
        def g(pat):
            m=re.search(pat,body); return m.group(1) if m else None
        name=g(r'\n\tname = "([^"]*)"')
        desc=g(r'\n\tdescription = "((?:[^"\\]|\\.)*)"')
        st=re.search(r'\n\tskillTypes = \{([^\n]*)\}',body)
        types=re.findall(r'SkillType\.(\w+)',st.group(1)) if st else []
        req=g(r'\n\trequireSkillTypes = \{([^\n]*)\}')
        reqt=re.findall(r'SkillType\.(\w+)',req) if req else []
        exc=g(r'\n\texcludeSkillTypes = \{([^\n]*)\}')
        exct=re.findall(r'SkillType\.(\w+)',exc) if exc else []
        support='\n\tsupport = true' in body
        # constant stats
        cs=re.findall(r'\{ "([^"]+)", (-?[\d\.]+) \}',body)
        stats=sorted(set(re.findall(r'"([a-z0-9_\+%]+)"',body)))
        # level 20 line(s)
        lv=re.findall(r'\[20\] = \{([^\n]*)\}',body)
        out[key]=dict(file=f.split('/')[-1],name=name,desc=desc,types=types,req=reqt,exc=exct,support=support,const=cs[:60],stats=stats[:200],lv20=lv[:3])
json.dump(out,open('/home/claude/research/skills.json','w'),ensure_ascii=False,indent=0)
print(len(out), sum(v['support'] for v in out.values()))
