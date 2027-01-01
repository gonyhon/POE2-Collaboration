-- 화염 덫(v10, 계획 장비)에 섞을 메커니즘 전수 측정 (2026-12-30)
-- 1) 보조 젬 485종을 5칸 각각에 교체  2) 저주·표식·전령·오라·버프 스킬 추가
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base0=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local BN=os.getenv("TB") or "Heavy Trap"
local LC=os.getenv("LC") or ""
if (os.getenv("GOOD") or "")~="" then base0=base0:gsub("36%% increased Physical Damage\n153%% increased Physical Damage\nAdds 8 to 13 Physical Damage\n","70%% increased Physical Damage\n172%% increased Physical Damage\nAdds 40 to 72 Physical Damage\n") end
for a,b in (os.getenv("WSUB") or ""):gmatch("([^|;]+)|([^;]*)") do local n0=base0 base0=base0:gsub((a:gsub("\\n","\n"):gsub("%%","%%%%")),(b:gsub("\\n","\n"):gsub("%%","%%%%")),1) assert(n0~=base0,"WSUB fail "..a) end
local base=base0:gsub("Chaotic Fitting\nHeavy Trap\nQuality: 20\nImplicits: 2\nTrap Rearm time is 4 seconds\nTraps have 100%% Surpassing Chance to Rearm\n", function()
  local imp={["Heavy Trap"]="Implicits: 2\nTrap Rearm time is 4 seconds\nTraps have 100% Surpassing Chance to Rearm\n",["Lethal Trap"]="Implicits: 1\nGrants Skill: Shrapnel Trap\n",["Medallion Trap"]="Implicits: 1\nGrants Skill: Shrapnel Trap\n"}
  return "Chaotic Fitting\n"..BN.."\nQuality: 20\n"..imp[BN]..(LC~="" and (LC.."% increased Critical Hit Chance\n") or "") end)
assert(base~=base0 or BN=="Heavy Trap")
local P="/home/claude/poe2-collaboration/build-references/passive-tree-1.0/"
local ASC={1894,27091,36668,38263,45406,56451,58418}
PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local SUP={"Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"}
local sel=json.decode(io.open(P.."final-fire-trap-oil-v10-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs(ASC) do t[#t+1]=tostring(v) end
loadBuildFromXML(base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end),"mix")
local L=build.skillsTab.socketGroupList
for _,g in ipairs(L) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
local function ft(s) local r="Fire Trap 19/20  1" for _,v in ipairs(s) do r=r.."\n"..v.." 20/0  1" end return r end
build.skillsTab:PasteSocketGroup(ft(SUP)) local FG=#L
local c=build.configTab.input
c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true c.conditionCritRecently=true
build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"F439")
local jslot
local EXTRA=""
local function score()
  build.mainSocketGroup=FG build.buildFlag=true runCallback("OnFrame")
  if not jslot then for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end end
  local cf=build.calcsTab:GetMiscCalculator()
  build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..PLAN..EXTRA) local it=build.itemsTab.displayItem it:BuildModList()
  local o=cf({repSlotName=jslot,repItem=it}) if not WP then WP=1 local w=build.itemsTab.items[1] local wd=w.weaponData[1] io.stderr:write("WPN "..w.baseName.." crit "..wd.CritChance.." phys "..tostring(wd.PhysicalMin).."-"..tostring(wd.PhysicalMax).." fire "..tostring(wd.FireMin).." hit "..tostring(o.TotalDPS).." ign "..tostring(o.IgniteDPS).." avgFire "..tostring(o.FireHitAverage or o.AverageHit).."\n") end
  return (o.IgniteDPS or 0)+(o.PoisonDPS or 0)+(o.BleedDPS or 0)+0.7*(o.TotalDPS or 0), o
end
local function setSup(s) table.remove(L,FG) build.skillsTab:PasteSocketGroup(ft(s)) local g=table.remove(L) table.insert(L,FG,g) end
local b,ob=score()
io.stderr:write(string.format("BASE %.0f ign %.0f hit %.0f pois %.0f bleed %.0f\n",b,ob.IgniteDPS or 0,ob.TotalDPS or 0,ob.PoisonDPS or 0,ob.BleedDPS or 0))
local res={base=b,sup={},skill={}}
local function T(lbl,extra,sups)
  EXTRA=extra and ("\n"..extra) or "" if sups then setSup(sups) end
  local v,o=score() EXTRA="" setSup(SUP)
  print(string.format("CNV %-40s 점화 %.0f (%+.1f%%) 치확 %.1f%% 치배 %.2f",lbl,o.IgniteDPS or 0,100*((o.IgniteDPS or 0)/313061-1),o.CritChance or 0,o.CritMultiplier or 0))
end
local function sw(k,n) local s2={} for i,x in ipairs(SUP) do s2[i]=x end s2[k]=n return s2 end
T(BN.." 로컬치확 "..LC)
do return end
local FAM=json.decode(io.open("/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230/supports.json"):read("*a"))
for n in pairs(FAM) do local cur=true for _,x in ipairs(SUP) do if x==n then cur=false end end
  if cur then local best,bk,bo=-1,0,nil
    for k=1,5 do local s={} for i,x in ipairs(SUP) do s[i]=x end s[k]=n setSup(s) local v,o=score() if v>best then best,bk,bo=v,k,o end end
    if best>b*1.01 then res.sup[#res.sup+1]={n=n,v=best,slot=SUP[bk],ign=bo.IgniteDPS or 0,hit=bo.TotalDPS or 0,pois=bo.PoisonDPS or 0,bleed=bo.BleedDPS or 0} end
  end end
setSup(SUP)
-- 2) 추가 스킬
local gems=io.open("Data/Gems.lua"):read("*a")
local cands={}
for b2 in gems:gmatch('%["Metadata/Items/Gems/[^"]+"%] = (%b{})') do
  local nm=b2:match('\n\t\tname = "([^"]+)"') local tier=tonumber(b2:match('Tier = (%d+)') or 0)
  local tg=b2:match('tags = (%b{})') or ""
  if nm and tier>0 and not b2:find('gemType = "Support"') and (tg:find('curse') or tg:find('mark') or tg:find('herald') or tg:find('aura') or tg:find('buff') or tg:find('persistent') or tg:find('banner')) then cands[#cands+1]=nm end
end
for _,nm in ipairs(cands) do
  build.skillsTab:PasteSocketGroup(nm.." 20/0  1") local g=L[#L] g.enabled=true
  local cv=build.configTab.input cv.conditionEnemyCursed=true cv.conditionEnemyMarked=true
  local v,o=score()
  table.remove(L) cv.conditionEnemyCursed=nil cv.conditionEnemyMarked=nil
  if v>b*1.01 then res.skill[#res.skill+1]={n=nm,v=v,ign=o.IgniteDPS or 0,hit=o.TotalDPS or 0,pois=o.PoisonDPS or 0,bleed=o.BleedDPS or 0} end
end
table.sort(res.sup,function(a,b) return a.v>b.v end) table.sort(res.skill,function(a,b) return a.v>b.v end)
io.open("/home/claude/poe2-collaboration/build-references/fire-check-20261230/mix.json","w"):write(json.encode(res))
for i=1,math.min(25,#res.sup) do local x=res.sup[i] print(string.format("SUP %-28s %+6.1f%% (%s 대체) ign %.0f hit %.0f pois %.0f bleed %.0f",x.n,100*(x.v/b-1),x.slot,x.ign,x.hit,x.pois,x.bleed)) end
for i=1,math.min(25,#res.skill) do local x=res.skill[i] print(string.format("SKL %-28s %+6.1f%% ign %.0f hit %.0f pois %.0f bleed %.0f",x.n,100*(x.v/b-1),x.ign,x.hit,x.pois,x.bleed)) end
