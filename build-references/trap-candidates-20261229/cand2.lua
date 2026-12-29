-- 완성 후보 일괄 평가 (2026-12-29). 트리 v10 + 전직 7노드, 장비 최종 계획 보석 대리, 냉기 그룹 끔.
-- 계산기는 호출 시점의 설정·주 스킬을 읽으므로 호출마다 맞춘다.
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local TREE=os.getenv("TREE") or "/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v10-lv90.json"
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open(TREE):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"c")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
local function grp(txt) build.skillsTab:PasteSocketGroup(txt) return #build.skillsTab.socketGroupList end
local function ft(s) local r="Fire Trap 19/20  1" for _,v in ipairs(s) do r=r.."\n"..v.." 20/0  1" end return r end
local SUP={"Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"}
local GFT=grp(ft(SUP))
local GCO=grp("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1")
local GPO=grp("Poison Trap 19/20  1\nElemental Armament II 20/0  1\nConcentrated Area 20/0  1\nFire Attunement 20/0  1\nElemental Focus 20/0  1")
do local g=build.skillsTab.socketGroupList[GPO] g.gemList[1].statSet={PoisonTrapPlayer=2} g.gemList[1].statSetCalcs={PoisonTrapPlayer=2} end
local function setFT(s) local L=build.skillsTab.socketGroupList build.skillsTab:PasteSocketGroup(ft(s)) local ng=table.remove(L) table.remove(L,GFT) table.insert(L,GFT,ng) end
local PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local JS="Jewel 15438"
local function item(extra) build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..(extra or PLAN)) local it=build.itemsTab.displayItem it:BuildModList() return it end
local function boss(st,shock) local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.enemyChaosResist=25 c.conditionEnemyIgnited=true c.conditionCritRecently=true c.conditionEnemyShocked=shock or nil build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",st or 3,"F439") end
local function map() local c=build.configTab.input c.enemyIsBoss="None" c.enemyLevel=80 c.enemyFireResist=0 c.enemyChaosResist=0 c.conditionEnemyIgnited=true c.conditionCritRecently=true c.conditionEnemyShocked=nil build.configTab:BuildModList() end
build.mainSocketGroup=GFT boss() build.buildFlag=true runCallback("OnFrame") local calc=build.calcsTab:GetMiscCalculator()
local function run(g,cfg,extra) build.mainSocketGroup=g cfg() return calc({repSlotName=JS, repItem=item(extra)}) end
local R={}
local function rec(k,v) R[k]=v print(k, type(v)=="number" and string.format("%.0f",v) or tostring(v)) end
-- A: 현행 확장(v10)
local o=run(GFT,function() boss(3) end) rec("A_boss_ign",o.IgniteDPS) rec("A_boss_hit",o.AverageDamage) rec("A_ign_dur",o.IgniteDuration) rec("life_es",o.Life+o.EnergyShield)
rec("A_map_FT",run(GFT,map).AverageDamage) rec("A_map_CO",run(GCO,map).AverageDamage)
rec("A_boss_ign_shock",run(GFT,function() boss(3,true) end).IgniteDPS)
-- A+Multitrap: 보조 1칸 교체, 동시 판정 수 증가(중첩 6/8 가정)
for i=1,5 do local s={unpack(SUP)} local old=s[i] s[i]="Multitrap" setFT(s)
  rec("AM_"..old.."_st6",run(GFT,function() boss(6) end).IgniteDPS) rec("AM_"..old.."_st8",run(GFT,function() boss(8) end).IgniteDPS) end
setFT(SUP)
-- B: 독 덫 가스 폭발(화염 덫이 기폭) 타격·점화
o=run(GPO,function() boss(3) end) rec("B_gas_boss_hit",o.AverageDamage) rec("B_gas_boss_ign",o.IgniteDPS or 0) rec("B_gas_ignchance",o.IgniteChance or 0) rec("B_gas_map",run(GPO,map).AverageDamage)
-- C: 숙성 은신 기폭 창 — Calculated Traps(보조 교체) + 수동 배율 줄
for i=1,5 do local s={unpack(SUP)} local old=s[i] s[i]="Calculated Traps" setFT(s)
  rec("CC_"..old.."_base",run(GFT,function() boss(5,true) end).IgniteDPS) end
setFT({"Calculated Traps","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"})
local FID="65% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local W={
 {"C_win_min", FID.."\n20% more Damage\n+100% to Critical Damage Bonus"},                         -- Fidelio(투구 치확 -25), LNT 20%, 숙성 +100%
 {"C_win_mid", FID.."\n20% more Damage\n+100% to Critical Damage Bonus\n50% increased Damage"},     -- + Careful Planning
 {"C_win_max", FID.."\n20% more Damage\n+100% to Critical Damage Bonus\n50% increased Damage\n20% more Damage"}, -- + 어둠 10
}
for _,w in ipairs(W) do for _,st in ipairs({4,6}) do rec(w[1].."_st"..st, run(GFT,function() boss(st,true) end,w[2]).IgniteDPS) end end
rec("C_nonwin_st3", run(GFT,function() boss(3) end,FID).IgniteDPS)

setFT({"Concentrated Area","Calculated Traps","Fire Attunement","Searing Flame III","Swift Affliction II"})
for _,st in ipairs({4,6}) do
 rec("Cp_noLNT_noPrime_st"..st, run(GFT,function() boss(st) end).IgniteDPS)
 rec("Cp_LNT_prime_st"..st, run(GFT,function() boss(st) end,PLAN.."\n20% more Damage\n+100% to Critical Damage Bonus").IgniteDPS)
 rec("Cp_LNT_prime_shock_st"..st, run(GFT,function() boss(st,true) end,PLAN.."\n20% more Damage\n+100% to Critical Damage Bonus").IgniteDPS)
 rec("Cp_LNT_primeInc_st"..st, run(GFT,function() boss(st) end,PLAN.."\n20% more Damage\n100% increased Critical Damage Bonus").IgniteDPS)
end
