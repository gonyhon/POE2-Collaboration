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

local SUP=json.decode(io.open(os.getenv("SUPJSON")):read("*a")).sups
local spec=build.spec
local function clearAsc() for id,n in pairs(spec.allocNodes) do if n.ascendancyName and not n.isAscendancyStart then n.alloc=false spec.allocNodes[id]=nil end end spec:BuildAllDependsAndPaths() end
local function nAsc() local k=0 for id,n in pairs(spec.allocNodes) do if n.ascendancyName and not n.isAscendancyStart then k=k+1 end end return k end
local function ev() build.buildFlag=true runCallback("OnFrame") local o=build.calcsTab.mainOutput if MIN then local m=o.Minion or {} return m.CombinedDPS or m.TotalDPS or 0 end return o.CombinedDPS or 0 end
score(SUP)
local res={}
for cid=1,11 do local cl=spec.tree.classes[cid] if cl then
  spec:SelectClass(cid)
  for aid,ac in pairs(spec.curClass.classes) do if aid>0 then
    spec:SelectAscendClass(aid) clearAsc()
    local base=ev()
    local nots={} for id,n in pairs(spec.nodes) do if n.ascendancyName==ac.name and n.isNotable then local tn=spec.tree.nodes[id] if tn.isMultipleChoiceVariant and tn.options then for _,op in ipairs(tn.options) do nots[#nots+1]={id=id,eff=op.effectId,name=op.name} end else nots[#nots+1]={id=id,name=n.dn} end end end
    local chosen={} local cur=base
    for round=1,4 do local best,bv,bn=nil,cur,nil
      for _,c in ipairs(nots) do if not spec.nodes[c.id].alloc then
        local keep={} for id,m in pairs(spec.allocNodes) do keep[id]=m end
        if c.eff then spec:SwitchVariantNode(c.id,c.eff) end
        spec:AllocNode(spec.nodes[c.id]) local cnt=nAsc() local n=c
        if cnt<=8 then local v=ev() if v>bv then best,bv=n,v end end
        for id,m in pairs(spec.allocNodes) do if not keep[id] then m.alloc=false spec.allocNodes[id]=nil end end spec:BuildAllDependsAndPaths()
      end end
      if not best then break end if best.eff then spec:SwitchVariantNode(best.id,best.eff) end spec:AllocNode(spec.nodes[best.id]) chosen[#chosen+1]=best.name cur=bv
    end
    res[#res+1]={cls=cl.name,asc=ac.name,base=base,val=cur,ratio=cur/math.max(base,1e-9),nodes=chosen,pts=nAsc()}
    io.stderr:write("ASC ",cl.name,"/",ac.name," ",string.format("%.3f",cur/math.max(base,1e-9))," ",table.concat(chosen,"; "),"\n")
    clearAsc()
  end end
end end
table.sort(res,function(a,b) return a.ratio>b.ratio end)
io.open(os.getenv("OUT"),"w"):write(json.encode(res))
