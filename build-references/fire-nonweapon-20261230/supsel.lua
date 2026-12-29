-- 보조 젬 중립 선택 (2026-12-30). env SKILL, SKID(옵션), MINION(1이면 하수인 점수), OUT
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local SK=os.getenv("SKILL") local SKID=os.getenv("SKID") if SKID=="" then SKID=nil end local MIN=os.getenv("MINION")=="1"
local CLS=os.getenv("CLS") or "Witch"
local CLSID={Witch=1,Ranger=2,Duelist=3,Shadow=4,Warrior=6,Sorceress=7,Huntress=8,Mercenary=9,Monk=10,Druid=11}
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', '%1"'):gsub('(<Spec [^>]-)classId="%d+"', '%1classId="'..CLSID[CLS]..'"'):gsub('(<Spec [^>]-)ascendClassId="%d+"','%1ascendClassId="0"')
loadBuildFromXML(x,"s")
local TPL={["Helmet"]="Ancestral Tiara",["Body Armour"]="Vile Robe",["Gloves"]="Vaal Wraps",["Boots"]="Elaborate Sandals",["Belt"]="Ornate Belt",["Ring 1"]="Gold Ring",["Ring 2"]="Iron Ring",["Amulet"]="Lapis Amulet"}
local ATK=os.getenv("ATTACK")=="1"
local DMG=ATK and "60% increased Critical Hit Chance\n+35% to Critical Damage Bonus\n40% increased Fire Damage\n20% increased Attack Speed" or MIN and "+3 to Level of all Minion Skills\n40% increased Minion Damage\n20% increased Minion Attack and Cast Speed" or "+3 to Level of all Spell Skills\n60% increased Critical Hit Chance\n+35% to Critical Damage Bonus\n40% increased Fire Damage\n20% increased Cast Speed"
local function equip(slot,raw) build.itemsTab:CreateDisplayItemFromRaw(raw) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots[slot]:SetSelItemId(it.id) end
for slot,base in pairs(TPL) do equip(slot,"Rarity: RARE\nNeutral "..slot.."\n"..base.."\n+90 to maximum Life\n+30% to all Elemental Resistances\n+30 to all Attributes"..(slot=="Amulet" and "\n"..DMG or "")) end
local WB=os.getenv("WBASE") if WB and WB~="" then equip("Weapon 1","Rarity: RARE\nNeutral Weapon\n"..WB.."\n100% increased Physical Damage\nAdds 20 to 35 Physical Damage\nAdds 40 to 70 Fire Damage") else equip("Weapon 1","Rarity: RARE\nNeutral Wand\nWithered Wand\n+30 to maximum Mana") end
if build.itemsTab.slots["Weapon 2"] then build.itemsTab.slots["Weapon 2"]:SetSelItemId(0) end
for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") then s:SetSelItemId(0) end end
build.itemsTab:PopulateSlots()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
local c=build.configTab.input
c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=30 c.enemyColdResist=30 c.enemyLightningResist=30 c.enemyChaosResist=25
c.conditionEnemyIgnited=true c.conditionCritRecently=true
build.configTab:BuildModList()
local SS=os.getenv("STATSET") local function txt(sups) local r=(SKID and ("skillId:"..SKID.." ") or "")..SK.." 20/20  1" for _,v in ipairs(sups) do r=r.."\n"..v.." 20/0  1" end return r end
local L=build.skillsTab.socketGroupList
local FG
local function score(sups)
  if FG then table.remove(L,FG) end
  build.skillsTab:PasteSocketGroup(txt(sups)) FG=#L
  local g=L[FG] if MIN then g.mainActiveSkill=1 end if os.getenv("MAINACT") and os.getenv("MAINACT")~="" then g.mainActiveSkill=tonumber(os.getenv("MAINACT")) end if SS and SS~="" then local k,v=SS:match("(%w+)=(%d+)") g.gemList[1].statSet={[k]=tonumber(v)} g.gemList[1].statSetCalcs={[k]=tonumber(v)} end
  build.mainSocketGroup=FG build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput
  local s
  if MIN then local m=o.Minion or {} s=m.CombinedDPS or m.TotalDPS or 0 else s=o.CombinedDPS or 0 end
  return s,o
end
local FAM=json.decode(io.open("/home/claude/poe2-collaboration/build-references/fire-nonweapon-20261230/supports.json"):read("*a"))
local base=score({})
io.stderr:write("BASE ",base,"\n")
local single={}
for n,f in pairs(FAM) do local s=score({n}) if s>base*1.005 then single[#single+1]={n=n,s=s} end end
table.sort(single,function(a,b) return a.s>b.s end)
local top={} for i=1,math.min(18,#single) do top[i]=single[i].n end
local chosen={} local cur=base local used={}
for k=1,5 do local best,bs=nil,cur
  for _,n in ipairs(top) do if not used[FAM[n]] then local t={} for _,v in ipairs(chosen) do t[#t+1]=v end t[#t+1]=n local s=score(t) if s>bs then best,bs=n,s end end end
  if not best then break end chosen[#chosen+1]=best used[FAM[best]]=true cur=bs io.stderr:write("PICK ",k," ",best," ",bs,"\n") end
local _,o=score(chosen)
local res={skill=SK,base=base,final=cur,sups=chosen,single={},hit=o.TotalDPS,ign=o.IgniteDPS,dot=o.TotalDot,cdps=o.CombinedDPS,speed=o.Speed,avg=o.AverageHit}
for i=1,math.min(12,#single) do res.single[i]={single[i].n,math.floor(single[i].s)} end
io.open(os.getenv("OUT"),"w"):write(json.encode(res))
print(json.encode(res))
