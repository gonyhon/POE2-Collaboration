import re,json
exec(open('final.py').read().split("for nm in ['Aggravation'")[0].replace("print(","(lambda *a,**k:None)("))
ko=json.load(open('/tmp/konames.json'))
def attrs(have):
    s=d=a=0
    for x in have:
        for st in N[x].get('stats',[]):
            m=re.match(r'\+(\d+) to (Strength|Dexterity|Intelligence|Strength and Dexterity|all Attributes)',st)
            if m:
                v=int(m.group(1)); t=m.group(2)
                if 'Strength' in t: s+=v
                if 'Dexterity' in t: d+=v
        if N[x].get('isAttribute') or (N[x].get('name') in ('Attribute','Attributes')): a+=1
    return s,d,a
print('base84 str,dex,anyAttrNodes',attrs(have), len(have)-1)
cands=['Specialised Shots','Rapid Reload','Aggravation','Chakra of Life','Goring','Infused Flesh','Battle-hardened','Feel no Pain','Backup Plan','Relentless','Blur','Hard to Kill','Saqawal\'s Hide','Saqawal\'s Talon','Insulated Treads','Strong Chin','Escape Velocity','Freedom of Movement','Catlike Agility','Afterimage','Agile Succession','Defiance','Tolerant Equipment','Enduring Deflection','Heart Tissue','Thickened Arteries','Beef','Full Salvo','Giantslayer','Finality','Bloodletting','Pile On']
for nm in cands:
    try:
        p=inc(have,nm); print('  +%2d %-22s %s | %s'%(len(p),nm,ko.get(str(nid(nm)[0])),' / '.join(N[nid(nm)[0]]['stats'])[:100]))
    except Exception as e: print(nm,'ERR',e)
print('---- add pack')
pack=['Specialised Shots','Agile Succession','Blur','Battle-hardened','Feel no Pain','Escape Velocity','Catlike Agility','Aggravation','Freedom of Movement','Rapid Reload']
for nm in pack:
    p=inc(have,nm); have|=set(p); print('%3d +%2d %s (%s)'%(len(have)-1,len(p),nm,ko.get(str(nid(nm)[0]))))
print('attrs',attrs(have))
