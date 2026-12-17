import os,sys,json; sys.path.insert(0,'.')
os.environ['CRIT']='1'
import fair_pcst as F
ws,wg,wd,wc=map(float,sys.argv[1:5])
sel=F.solve({'inc':1.0,'cs':ws,'gain':wg,'cd':wd,'cc':wc},tl=150)
v,c,ch,cm=F.evalsel(sel)
json.dump(sel,open('swc_%s_%s_%s_%s.json'%(ws,wg,wd,wc),'w'))
print('cs %.1f gain %.1f cd %.2f cc %.2f → 지수 %.2f 치명 %.1f%% 배율 %.2f'%(ws,wg,wd,wc,v,ch*100,cm),c,flush=True)
