-- 쉐도우 화염(v10, 계획 장비)에서 무기 세트2 석궁 스킬 보스 DPS (2026-12-30)
-- env SKILLS(json 목록), OUT. 석궁: Siege Crossbow 중립 옵션(G2와 같음). 보조: 485종 단독 측정 → 상위 12에서 5칸 탐욕
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local P="/home/claude/poe2-collaboration/build-references/passive-tree-1.0/"
local ASC={1894,27091,36668,38263,45406,56451,58418}
local PLAN="90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local TREE=os.getenv("TREE") if TREE=="" then TREE=nil end
local sel=json.decode(io.open(TREE or (P.."final-fire-trap-oil-v10-lv90.json")):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs(ASC) do t[#t+1]=tostring(v) end
loadBuildFromXML(base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end),"xb")
local L=build.skillsTab.socketGroupList
for _,g in ipairs(L) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nNeutral Crossbow\nSiege Crossbow\n100% increased Physical Damage\nAdds 20 to 35 Physical Damage\nAdds 40 to 70 Fire Damage")
local XB=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots["Weapon 1"]:SetSelItemId(XB.id)
if build.itemsTab.slots["Weapon 2"] then build.itemsTab.slots["Weapon 2"]:SetSelItemId(0) end
build.itemsTab:PopulateSlots()
local c=build.configTab.input
c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.enemyColdResist=30 c.enemyLightningResist=30 c.enemyChaosResist=25 c.conditionEnemyIgnited=true c.conditionCritRecently=true
local CFGX=os.getenv("CFGX") if CFGX and CFGX~="" then for k,v in pairs(json.decode(CFGX)) do c[k]=v end end
build.configTab:BuildModList()
local jslot
local FG
local SS={["Gas Grenade"]={ToxicGrenadePlayer=3}}
local function setG(sk,sups) if FG then table.remove(L,FG) end local r=sk.." 20/20  1" for _,v in ipairs(sups) do r=r.."\n"..v.." 20/0  1" end build.skillsTab:PasteSocketGroup(r) FG=#L if SS[sk] then L[FG].gemList[1].statSet=SS[sk] L[FG].gemList[1].statSetCalcs=SS[sk] end end
local function score()
  build.mainSocketGroup=FG build.buildFlag=true runCallback("OnFrame")
  if not jslot then for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") and s.nodeId and build.spec.allocNodes[s.nodeId] and (not s.selItemId or s.selItemId==0) then jslot=name end end end
  local cf=build.calcsTab:GetMiscCalculator()
  build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..PLAN) local it=build.itemsTab.displayItem it:BuildModList()
  local o=cf({repSlotName=jslot,repItem=it})
  local s=math.max(o.CombinedDPS or 0,(o.TotalDPS or 0)+(o.IgniteDPS or 0)+(o.BleedDPS or 0)+(o.PoisonDPS or 0))
  return s,o
end
local FAM=json.decode(io.open("/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230/supports.json"):read("*a"))
local res={}
local FIX=os.getenv("FIXSUP") and json.decode(os.getenv("FIXSUP"))
for _,sk in ipairs(json.decode(os.getenv("SKILLS"))) do
  local chosen,cur
  if FIX and FIX[sk] then chosen=FIX[sk] setG(sk,chosen) cur=score() else
  setG(sk,{}) local b=score()
  local single={} for n in pairs(FAM) do setG(sk,{n}) local v=score() if v>b*1.005 then single[#single+1]={n=n,v=v} end end
  table.sort(single,function(a,b2) return a.v>b2.v end)
  chosen={} cur=b local used={}
  for k=1,5 do local best,bv=nil,cur
    for i=1,math.min(12,#single) do local n=single[i].n if not used[FAM[n]] then local tt={} for _,x in ipairs(chosen) do tt[#tt+1]=x end tt[#tt+1]=n setG(sk,tt) local v=score() if v>bv then best,bv=n,v end end end
    if not best then break end chosen[#chosen+1]=best used[FAM[best]]=true cur=bv end
  end
  setG(sk,chosen) local v,o=score()
  res[#res+1]={skill=sk,dps=v,hit=o.TotalDPS or 0,ign=o.IgniteDPS or 0,bleed=o.BleedDPS or 0,pois=o.PoisonDPS or 0,sups=chosen,speed=o.Speed,life=o.Life,es=o.EnergyShield}
  io.stderr:write(string.format("XB %-24s %.0f hit %.0f ign %.0f | %s\n",sk,v,o.TotalDPS or 0,o.IgniteDPS or 0,table.concat(chosen,", ")))
  io.open(os.getenv("OUT"),"w"):write(json.encode(res))
end
