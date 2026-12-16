import re,json
src=open('/tmp/pob/src/Data/Gems.lua',encoding='utf-8').read()
blocks=re.split(r'\n\t\["(Metadata/[^"]+)"\] = \{',src)
out=[]
for i in range(1,len(blocks),2):
    b=blocks[i+1]
    g=lambda p:(re.search(p,b).group(1) if re.search(p,b) else None)
    out.append(dict(id=blocks[i],name=g(r'\n\t\tname = "([^"]*)"'),eff=g(r'grantedEffectId = "([^"]*)"'),type=g(r'gemType = "([^"]*)"'),tags=g(r'tagString = "([^"]*)"'),weap=g(r'weaponRequirements = "([^"]*)"'),tier=g(r'Tier = (\d+)'),str=g(r'reqStr = (\d+)'),dex=g(r'reqDex = (\d+)'),int=g(r'reqInt = (\d+)')))
json.dump(out,open('/tmp/xbs/gems.json','w'),indent=0)
print(len(out))
for o in out:
    if o['weap'] and 'Crossbow' in o['weap']: print('XB',o['name'],o['tier'],o['tags'],o['weap'])
