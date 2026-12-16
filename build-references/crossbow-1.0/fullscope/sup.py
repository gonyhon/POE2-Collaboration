import re,glob,json
SK={}
for f in glob.glob('/tmp/pobchk/dp/src/Data/Skills/*.lua'):
    s=open(f).read()
    for m in re.finditer(r'\nskills\["([^"]+)"\] = \{',s):
        k=m.group(1); i=m.start(); j=s.find('\nskills["',i+10); b=s[i:j if j>0 else len(s)]
        g=lambda pat: re.search(pat,b,re.S)
        nm=g(r'\n\tname = "([^"]*)"'); 
        st=g(r'\n\tskillTypes = \{(.*?)\}')
        rq=g(r'\n\trequireSkillTypes = \{(.*?)\}'); ex=g(r'\n\texcludeSkillTypes = \{(.*?)\}')
        sup='support = true' in b
        d=g(r'\n\tdescription = "([^"]*)"')
        cs=re.findall(r'\{ "([^"]+)", (-?[\d.]+) \}',b)
        stl=re.findall(r'\n\t\t\tstats = \{(.*?)\n\t\t\t\}',b,re.S)
        stats=[re.findall(r'"([^"]+)"',x) for x in stl]
        lv=re.findall(r'\[1\] = \{([^\n]*)\}',b)
        SK[k]=dict(file=f.split('/')[-1],name=nm.group(1) if nm else k,support=sup,types=re.findall(r'SkillType\.(\w+)',st.group(1)) if st else [],
                   req=re.findall(r'SkillType\.(\w+)',rq.group(1)) if rq else [],ex=re.findall(r'SkillType\.(\w+)',ex.group(1)) if ex else [],
                   desc=d.group(1) if d else '',const=cs,stats=stats,lv1=lv[:3],hidden='hidden = true' in b)
json.dump(SK,open('skills_all.json','w'))
print(len(SK), sum(1 for v in SK.values() if v['support']))
