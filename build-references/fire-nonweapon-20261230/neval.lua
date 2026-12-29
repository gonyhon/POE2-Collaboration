-- 중립 평가 틀 (2026-12-29). SPEC(json): cls, asc, ascNodes[이름], tree(json 경로|nil), groups[텍스트], main(인덱스), statSet{id=idx}, weapon(raw), weapon2(raw|nil), dmg(보석 대리 줄), cfg{}, stacks, score("hit"|"ign"|"both"), mode("eval"|"marg"), out
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local S=json.decode(io.open(os.getenv("SPEC")):read("*a"))
local CLS={Witch=1,Ranger=2,Duelist=3,Shadow=4,Warrior=6,Sorceress=7,Huntress=8,Mercenary=9,Monk=10,Druid=11}
local START={Witch=54447,Ranger=50459,Duelist=50986,Shadow=44683,Warrior=47175,Sorceress=54447,Huntress=50459,Mercenary=50986,Monk=44683,Druid=61525}
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local nodes={}
if S.tree then for _,v in ipairs(json.decode(io.open(S.tree):read("*a"))) do nodes[#nodes+1]=tostring(v) end end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(nodes,",")..'"' end)
x=x:gsub('(<Spec [^>]-)classId="%d+"', '%1classId="'..CLS[S.cls]..'"'):gsub('(<Spec [^>]-)ascendClassId="%d+"','%1ascendClassId="0"')
loadBuildFromXML(x,"n")
local spec=build.spec
-- 전직
local ascId=0 for aid,ac in pairs(spec.curClass.classes) do if ac.name==S.asc then ascId=aid end end
spec:SelectAscendClass(ascId)
for _,nm in ipairs(S.ascNodes or {}) do local done=false
  for id,tn in pairs(spec.tree.nodes) do if tn.ascendancyName==S.asc and tn.isMultipleChoiceVariant and tn.options then for _,op in ipairs(tn.options) do if op.name==nm then spec:SwitchVariantNode(id,op.effectId) spec:AllocNode(spec.nodes[id]) done=true end end end end
  if not done then for id,n in pairs(spec.nodes) do if n.ascendancyName==S.asc and n.dn==nm and not n.alloc then spec:AllocNode(n) break end end end
end
-- 트리 노드(연결 확인 없이 지정 목록을 할당)
for _,v in ipairs(nodes) do local n=spec.nodes[tonumber(v)] if n and not n.alloc then n.alloc=true spec.allocNodes[n.id]=n end end
spec:BuildAllDependsAndPaths()
-- 장비: 모두 중립 템플릿으로 교체
local TPL={["Helmet"]="Ancestral Tiara",["Body Armour"]="Vile Robe",["Gloves"]="Vaal Wraps",["Boots"]="Elaborate Sandals",["Belt"]="Ornate Belt",["Ring 1"]="Gold Ring",["Ring 2"]="Iron Ring",["Amulet"]="Lapis Amulet"}
local LIFE={["Helmet"]=90,["Body Armour"]=110,["Gloves"]=80,["Boots"]=80,["Belt"]=90,["Ring 1"]=60,["Ring 2"]=60,["Amulet"]=60}
local function equip(slot,raw) build.itemsTab:CreateDisplayItemFromRaw(raw) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots[slot]:SetSelItemId(it.id) end
for slot,base in pairs(TPL) do equip(slot,"Rarity: RARE\nNeutral "..slot.."\n"..base.."\n+"..LIFE[slot].." to maximum Life\n+30% to all Elemental Resistances\n+18 to all Attributes") end
equip("Weapon 1",S.weapon)
if build.itemsTab.slots["Weapon 2"] then build.itemsTab.slots["Weapon 2"]:SetSelItemId(0) end
for name,s in pairs(build.itemsTab.slots) do if name:find("Jewel") then s:SetSelItemId(0) end end
build.itemsTab:PopulateSlots()
-- 스킬
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
local base=#build.skillsTab.socketGroupList
for _,txt in ipairs(S.groups) do build.skillsTab:PasteSocketGroup(txt) end
local MAIN=base+(S.main or 1)
if S.mainName then for i,g in ipairs(build.skillsTab.socketGroupList) do if g.gemList[1] and g.gemList[1].nameSpec==S.mainName then MAIN=i end end end
if S.mainActive then build.skillsTab.socketGroupList[MAIN].mainActiveSkill=S.mainActive end
if S.statSet then local g=build.skillsTab.socketGroupList[MAIN] g.gemList[1].statSet=S.statSet g.gemList[1].statSetCalcs=S.statSet end
local function findMain() for i,g in ipairs(build.skillsTab.socketGroupList) do local ge=g.gemList[1] if ge and (ge.nameSpec==S.mainName or (ge.gemData and ge.gemData.name==S.mainName)) and g.enabled~=false then return i end end return MAIN end
local function cfg() local c=build.configTab.input for k,v in pairs(S.cfg or {}) do c[k]=v end c.enemyIsBoss=c.enemyIsBoss or "Pinnacle" c.enemyLevel=c.enemyLevel or 82 build.configTab:BuildModList() if S.stacks then build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",S.stacks,"F439") end end
build.mainSocketGroup=MAIN cfg() build.buildFlag=true runCallback("OnFrame")
local calc=build.calcsTab:GetMiscCalculator()
build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nBudget\nRuby\n"..(S.dmg or "+1 to Strength")) local JIT=build.itemsTab.displayItem JIT:BuildModList()
local jslot=nil
local function cf(arg) arg=arg or {} cfg() build.mainSocketGroup=findMain() if S.mainActive then build.skillsTab.socketGroupList[build.mainSocketGroup].mainActiveSkill=S.mainActive end
  -- 보석 대리: 장비 예산 줄(같은 양)을 아무 빈 슬롯 없이 '반지 2' 대신 넣지 않고, 계산 오버라이드로 장착
  arg.repSlotName="Amulet" build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nNeutral Amulet\nLapis Amulet\n+60 to maximum Life\n+30% to all Elemental Resistances\n+18 to all Attributes\n"..(S.dmg or "")) local am=build.itemsTab.displayItem am:BuildModList() arg.repItem=am
  local o=calc(arg)
  local hit=o.TotalDPS or 0 local ign=o.IgniteDPS or 0
  local sc=(S.score=="cdps" and (o.CombinedDPS or 0)) or (S.score=="ign" and ign) or (S.score=="hit" and hit) or (hit+ign)
  local mn=o.Minion or {} return {CDPS=o.CombinedDPS or 0,DOT=o.TotalDot or 0,BURN=o.BurningGroundDPS or 0,MIN=mn.TotalDPS or 0,MINC=mn.CombinedDPS or 0,FULL=o.FullDPS or 0,S=sc,HIT=hit,IGN=ign,AVG=o.AverageDamage or 0,Life=o.Life,ES=o.EnergyShield,Str=o.Str,Dex=o.Dex,Int=o.Int,RS=o.ReqStr or 0,RD=o.ReqDex or 0,RI=o.ReqInt or 0,CRIT=o.CritChance,EHP=o.TotalEHP}
end
local t0=calc({}) io.stderr:write("RAW calc avg ",tostring(t0.AverageDamage)," ign ",tostring(t0.IgniteDPS),"\n")
do cfg() build.mainSocketGroup=findMain() local o=calc({}) io.stderr:write("findMain ",findMain(),"\n") io.stderr:write("AFTERCFG avg ",tostring(o.AverageDamage),"\n") local c=build.configTab.input io.stderr:write("cfg boss ",tostring(c.enemyIsBoss)," lvl ",tostring(c.enemyLevel),"\n") end
for _,ln in ipairs({"","+3 to Level of all Trap Skills","60% increased Critical Hit Chance","40% increased Fire Damage"}) do
 build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nNeutral Amulet\nLapis Amulet\n+60 to maximum Life\n"..ln) local am=build.itemsTab.displayItem am:BuildModList()
 cfg() build.mainSocketGroup=findMain() local o=calc({repSlotName="Amulet",repItem=am}) io.stderr:write("TEST [",ln,"] avg ",tostring(o.AverageDamage)," ign ",tostring(o.IgniteDPS),"\n") end
local b=cf({})
-- DUMPKEYS
if os.getenv("DUMP") then local o=build.calcsTab.mainOutput build.mainSocketGroup=findMain() if S.mainActive then build.skillsTab.socketGroupList[build.mainSocketGroup].mainActiveSkill=S.mainActive end build.buildFlag=true runCallback("OnFrame") o=build.calcsTab.mainOutput for k,v in pairs(o) do if type(v)~="table" and (tostring(k):find("Trigger") or tostring(k):find("Energy") or k=="Speed" or k=="TotalDPS" or k=="AverageHit") then io.stderr:write("KEY ",k," ",tostring(v),"\n") end end local ms=build.calcsTab.mainEnv.player.mainSkill io.stderr:write("INFO ",tostring(ms.infoMessage)," | ",tostring(ms.infoMessage2)," | ",tostring(ms.infoTrigger),"\n") end
local ms=build.calcsTab.mainEnv and build.calcsTab.mainEnv.player.mainSkill
for _,sl in ipairs({"Weapon 1","Weapon 2","Amulet","Helmet"}) do local it=build.itemsTab.items[build.itemsTab.slots[sl].selItemId] io.stderr:write("SLOT ",sl," ",tostring(it and it.name),"\n") end
pcall(function() local mo=build.calcsTab.mainOutput io.stderr:write("MO avg ",tostring(mo.AverageDamage)," ign ",tostring(mo.IgniteDPS)," ignch ",tostring(mo.IgniteChance)," mainActive ",tostring(build.skillsTab.socketGroupList[MAIN].mainActiveSkill),"\n") end)
pcall(function() do local g=build.skillsTab.socketGroupList[findMain()] for i,sk in ipairs(g.displaySkillList or {}) do io.stderr:write("DISP ",i," ",sk.activeEffect.grantedEffect.name," ",sk.activeEffect.grantedEffect.id,"\n") end io.stderr:write("enabled ",tostring(g.enabled)," mainActive ",tostring(g.mainActiveSkill),"\n") end end)
io.stderr:write("MAIN ", tostring(ms and ms.activeEffect.grantedEffect.name), " group ", MAIN, "\n")
for i,g in ipairs(build.skillsTab.socketGroupList) do if g.enabled~=false then local t={} for _,ge in ipairs(g.gemList) do t[#t+1]=(ge.gemData and ge.gemData.name or ("?"..tostring(ge.nameSpec))) end io.stderr:write(i," ",table.concat(t,","),"\n") end end
if S.mode~="marg" then
  print(json.encode(b)) io.open(S.out or "/tmp/neval.json","w"):write(json.encode(b)) return
end
local res={base={S=b.S,life=b.Life,es=b.ES,str=b.Str,dex=b.Dex,int=b.Int,rs=b.RS,rd=b.RD,ri=b.RI},nodes={}}
local cnt=0
for id,n in pairs(spec.nodes) do
  if not n.ascendancyName and n.type~="Mastery" and n.type~="ClassStart" and not n.isJewelSocket and n.type~="Socket" then
    local o,mode
    if n.alloc then o=cf({removeNodes={[n]=true}}) mode=-1 else o=cf({addNodes={[n]=true}}) mode=1 end
    res.nodes[tostring(id)]={a=n.alloc and 1 or 0, s=(o.S-b.S)/math.max(b.S,1)*100*mode, life=(o.Life-b.Life)*mode, es=(o.ES-b.ES)*mode, str=(o.Str-b.Str)*mode, dex=(o.Dex-b.Dex)*mode, int=(o.Int-b.Int)*mode, name=n.dn, lock=0}
    cnt=cnt+1
  end
end
io.open(S.out or "/tmp/nmarg.json","w"):write(json.encode(res)) print("marg nodes",cnt,"base",b.S)
