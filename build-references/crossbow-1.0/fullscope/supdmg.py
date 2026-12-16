import json,re,sys
SK=json.load(open('skills_all.json')); C=json.load(open('compat.json'))
key=re.compile(r'damage|crit|penetrat|exposure|gain|_as_|final|speed|more|less|chance_to_deal_double|lucky|resist|ailment|ignite|shock|freeze|poison|bleed|electrocut|armour',re.I)
def info(k):
    v=SK[k]
    cs=[(a,b) for a,b in v['const'] if key.search(a)]
    st=[s for ss in v['stats'] for s in ss if key.search(s)]
    lv=v['lv1'][1] if len(v['lv1'])>1 else ''
    return v['name'],cs,st,lv
eng=sys.argv[1]
allsup=set().union(*[set(x['supports']) for x in C.values()])
for k in sorted(C[eng]['supports'],key=lambda k:SK[k]['name']):
    n,cs,st,lv=info(k)
    if not cs and not st: continue
    print(f"{n} | {cs} | {st[:4]} | {lv[:80]}")
