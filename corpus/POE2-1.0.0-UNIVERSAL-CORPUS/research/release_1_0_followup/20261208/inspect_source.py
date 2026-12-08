import json,re,collections
from pathlib import Path
root=Path(__file__).resolve().parents[3]
old=json.loads((root/'patches/patch_1_0_0_delta.json').read_text(encoding='utf8'))
source=json.loads((root/'research/release_1_0_followup/20261208/sources/d2252d10d0afb7ce.bin').read_bytes())
def text(n):
    if n.get('type')=='text': return n['text']
    if n.get('type')=='hardBreak':return '\n'
    return ''.join(text(c) for c in n.get('content',[]))
def slug(t):return re.sub(r'[^a-z0-9 -]','',t.lower()).replace(' ','-')
def items(n):
    if n['type']=='listItem':yield n
    for c in n.get('content',[]):yield from items(c)
counts=collections.Counter();sections={};ctx={};section=None
for i,n in enumerate(source['data']['content']['content']):
    if n['type']=='heading':
        section=slug(text(n));sections[section]=text(n)
    else:
        for row in items(n):counts[section]+=1
        if n['type']=='paragraph':ctx[i]=text(n)
for k,v in old['section_metadata'].items():
    if v['expected']!=counts[k]:print('COUNT DIFF',k,v['expected'],counts[k])
print('new sections',set(sections)-set(old['section_metadata']))
print('missing sections',set(old['section_metadata'])-set(sections))
print('actual rows',sum(counts.values()),'sections',len(sections),'context',ctx)
print('existing categories',old['category_counts'])
print('spoiler',json.dumps(source['data']['content']['content'][146],ensure_ascii=False)[:6500])
