# 비치명(현행) 대 치명타 식물 비교 (판단 모델). 보스 1명, 몸부림치는 덩굴 같은 명중 스킬 기준의 상대 배율.
import json,re,sys; sys.path.insert(0,'.')
from plan import *
def comp(sel,crit_on):
    c=dict(inc=0,gain=0,cs=0,cd=0,cc=0)
    for k in sel:
        for line in stats(k).split(' / '):
            if re.search(r'Minion|Attack|Totem|Bow|Melee|Shapeshift|Companion|Thorns|Ally|Allies|Curse|Invocation|Archon|Fragment|Buried|Flail|One Hand|Two Hand',line): continue
            if re.search(r"Killed Recently|haven't dealt",line): continue
            m=re.search(r'^(\d+)% increased (?:Spell |Physical |Spell Physical |Area |Spell Area )?Damage(?: with Plant Skills| with Hits| with Hits against Rare and Unique Enemies)?$',line) or \
              re.search(r'^(\d+)% increased Damage with Plant Skills$',line) or \
              re.search(r"^(\d+)% increased Damage if you've Triggered a Skill Recently$",line) or \
              re.search(r'^(\d+)% increased Physical Damage$',line)
            if m: c['inc']+=int(m.group(1)); continue
            m=re.search(r"^(\d+)% increased (?:Spell )?Damage if you've dealt a Critical Hit (?:Recently|in the past 8 seconds)$",line)
            if m:
                if crit_on: c['inc']+=int(m.group(1))
                continue
            m=re.search(r'^(?:Spells )?Gain (\d+)% of (?:Physical )?Damage as (?:E|e)xtra',line)
            if m and 'against' not in line and 'while' not in line: c['gain']+=int(m.group(1)); continue
            m=re.search(r'^(\d+)% (increased|reduced) (?:Cast|Skill) Speed$',line)
            if m: c['cs']+=int(m.group(1))*(1 if m.group(2)=='increased' else -1); continue
            m=re.search(r"^(\d+)% increased Cast Speed if you've dealt a Critical Hit Recently$",line)
            if m and crit_on: c['cs']+=int(m.group(1)); continue
            m=re.search(r'^(\d+)% increased Critical (?:Spell )?Damage Bonus(?: against Unique Enemies)?$',line)
            if m: c['cd']+=int(m.group(1)); continue
            m=re.search(r'^(\d+)% increased Critical Damage Bonus against Stunned',line)
            if m: c['cd']+=int(m.group(1))*0.5; continue
            m=re.search(r'^(\d+)% (increased|reduced) Critical Hit Chance$',line)
            if m: c['cc']+=int(m.group(1))*(1 if m.group(2)=='increased' else -1)
    return c
def index(c,gear_inc,more,crit=None):
    base=(1+(c['inc']+gear_inc)/100)*(1+c['gain']/100)*(1+c['cs']/100)*more
    if not crit: return base,0,1
    cc_inc,cd_gear,fo,sup=crit
    ch=min(1,0.10*(1+(c['cc']+cc_inc)/100)*(0.8 if sup else 1))
    cdb=1.0*(1+(c['cd']+cd_gear+(75 if sup else 0))/100)
    frac=ch+0.5*ch*(1-ch) if fo else ch
    cm=1+frac*cdb
    return base*cm,ch,cm
if __name__=="__main__":
    NC=json.load(open('sel-druid-plant-r1.json'))
    c0=comp(NC,False); b0,_,_=index(c0,100,1.30)
    print('비치명 현행 트리:',c0,' 지수 %.2f (기준 1.00)'%b0)
    for L in ('0.8',):
        S=json.load(open('sel-druid-plant-crit-r1.json')); c=comp(S,True)
        print('\n치명 트리 λ=%s'%L,c)
        for nm,cci,cdg,ginc in [('저투자(지팡이 주문 치명 +50%)',50+12+10,25,60),('중투자(+100%)',100+12+10,50,40),('고투자(+150%)',150+12+10,75,30)]:
            for fo in (True,False):
                for sup in (True,False):
                    more=1.0
                    v,ch,cm=index(c,ginc,more,(cci,cdg,fo,sup))
                    print('  %-26s %s %s 치명 %.0f%% 배율 %.2f → 지수 %.2f (현행 대비 %+.0f%%)'%(nm,'FO' if fo else '  ','초치명' if sup else '      ',ch*100,cm,v,(v/b0-1)*100))
    