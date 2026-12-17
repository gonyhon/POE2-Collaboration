import os,sys,json; sys.path.insert(0,'.')
os.environ['CRIT']='0'
import fair_pcst as F
ws=float(sys.argv[1]); wg=float(sys.argv[2])
sel=F.solve({'inc':1.0,'cs':ws,'gain':wg,'cd':0,'cc':0},tl=150)
v,c,ch,cm=F.evalsel(sel)
json.dump(sel,open('sw_%s_%s.json'%(ws,wg),'w'))
print('cs %.1f gain %.1f → 지수 %.2f'%(ws,wg,v),c,flush=True)
