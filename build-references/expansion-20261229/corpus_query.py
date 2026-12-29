import json,re,sys
C=json.load(open('/home/claude/mine/corpus.json'))
pat=re.compile(sys.argv[1]); excl=re.compile(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2] else None
seen=set(); n=0
for cat,name,txt in C:
    parts=[p for p in txt.split(' | ') if pat.search(p) and not (excl and excl.search(p))]
    if not parts: continue
    key=(cat[0],' | '.join(parts))
    if key in seen: continue
    seen.add(key); n+=1
    print(f"[{cat}] {name[:60]} :: {' | '.join(parts)[:300]}")
print('#',n,file=sys.stderr)
