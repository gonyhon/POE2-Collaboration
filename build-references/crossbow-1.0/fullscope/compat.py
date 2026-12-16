import json,re,sys
SK=json.load(open('skills_all.json'))
def match(expr,types):
    st=[]
    for t in expr:
        if t=='OR': b=st.pop(); st[-1]=st[-1] or b
        elif t=='AND': b=st.pop(); st[-1]=st[-1] and b
        elif t=='NOT': st[-1]=not st[-1]
        else: st.append(t in types)
    return any(st)
ENG={
 'frag':['FragmentationRoundsAmmoPlayer','FragmentationRoundsPlayer'],
 'permafrost':['PermafrostBoltsAmmoPlayer','PermafrostBoltsPlayer'],
 'plasma':['PlasmaBlastAmmoPlayer','PlasmaBlastPlayer'],
 'stormblast':['StormblastBoltsAmmoPlayer','StormblastBoltsPlayer'],
 'galvanic':['GalvanicRoundsAmmoPlayer','GalvanicRoundsPlayer'],
 'hv':['HighVelocityRoundsAmmoPlayer','HighVelocityRoundsPlayer'],
 'rapid':['RapidShotAmmoPlayer','RapidShotPlayer'],
 'expgren':['ExplosiveGrenadePlayer'],
 'hail':['HailstormRoundsAmmoPlayer','HailstormRoundsPlayer'],
 'siege':['SiegeCascadeAmmoPlayer','SiegeCascadePlayer'],
}
out={}
for e,ks in ENG.items():
    types=set()
    for k in ks: types|=set(SK[k]['types'])
    comp=[]
    for k,v in SK.items():
        if not v['support'] or v['hidden']: continue
        if v['ex'] and match(v['ex'],types): continue
        if v['req'] and not match(v['req'],types): continue
        if not v['req']: continue
        comp.append(k)
    out[e]={'types':sorted(types),'supports':comp}
    print(e,len(comp),sorted(types))
json.dump(out,open('compat.json','w'))
