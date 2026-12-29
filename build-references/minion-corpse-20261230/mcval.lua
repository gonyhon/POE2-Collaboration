-- 하수인 시체 폭발 결합 평가 (2026-12-30). neval 기반. 추가 SPEC: minionName, items{slot=raw}, conserve(0~1), sacrifice(bool). 점수 = DD 명중 DPS×min(1,시체공급/시전) + 점화 SPEC(json): cls, asc, ascNodes[이름], tree(json 경로|nil), groups[텍스트], main(인덱스), statSet{id=idx}, weapon(raw), weapon2(raw|nil), dmg(보석 대리 줄), cfg{}, stacks, score("hit"|"ign"|"both"), mode("eval"|"marg"), out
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
local calc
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
for slot,raw in pairs(S.items or {}) do equip(slot,raw) end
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
calc=build.calcsTab:GetMiscCalculator()
build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nBudget\nRuby\n"..(S.dmg or "+1 to Strength")) local JIT=build.itemsTab.displayItem JIT:BuildModList()
local jslot=nil
local function findG(nm) for i,g in ipairs(build.skillsTab.socketGroupList) do local ge=g.gemList[1] if ge and (ge.nameSpec==nm or (ge.gemData and ge.gemData.name==nm)) and g.enabled~=false then return i end end end
local AM=nil
local function amu() if not AM then build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nNeutral Amulet\nLapis Amulet\n+60 to maximum Life\n+30% to all Elemental Resistances\n+18 to all Attributes\n"..(S.dmg or "")) AM=build.itemsTab.displayItem AM:BuildModList() end return AM end
local function cf(arg) arg=arg or {}
  if not S.items or not S.items["Amulet"] then arg.repSlotName="Amulet" arg.repItem=amu() end
  -- 1) 하수인 패스
  local c=build.configTab.input
  cfg() build.mainSocketGroup=findG(S.minionName) local gm=build.skillsTab.socketGroupList[build.mainSocketGroup] gm.mainActiveSkill=1
  local om=calc(arg) local mn=om.Minion or {}
  local lrep=mn.Life or 0 local rev=om.MinionRevivalSpeed or 999
  local N,life=1,lrep
  if S.minionSet then local sum=0 N=#S.minionSet for _,m in ipairs(S.minionSet) do sum=sum+m.life0 end life=sum/N*lrep/S.minionSet[1].life0 end
  if S.corpseLife then life=S.corpseLife end
  local pTree=0 local function has(nm) for _,n in pairs(spec.allocNodes) do if n.dn==nm then return true end end if arg.addNodes then for n in pairs(arg.addNodes) do if n.dn==nm then return true end end end return false end
  local function removed(nm) if arg.removeNodes then for n in pairs(arg.removeNodes) do if n.dn==nm then return true end end end return false end
  if has("Meat Recycling") and not removed("Meat Recycling") then pTree=0.15 end
  -- 2) 시체 폭발 패스
  c.detonateDeadCorpseLife=math.floor(life) build.configTab:BuildModList() if S.stacks then build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",S.stacks,"F439") end
  build.mainSocketGroup=findMain()
  local o=calc(arg)
  c.detonateDeadCorpseLife=nil
  local p=(S.conserve or 0)+pTree
  local rate=N/math.max(rev,0.01)/math.max(1-p,0.05) if S.corpseLife then rate=999 end
  local spd=o.Speed or 1
  local frac=math.min(1,rate/math.max(spd,0.01))
  local hit=(o.TotalDPS or 0)*frac local ign=o.IgniteDPS or 0
  local sc=hit+ign
  return {S=sc,HIT=hit,HITRAW=o.TotalDPS or 0,IGN=ign,AVG=o.AverageDamage or 0,SPD=spd,RATE=rate,FRAC=frac,MLIFE=life,REV=rev,N=N,Life=o.Life,ES=o.EnergyShield,Str=o.Str,Dex=o.Dex,Int=o.Int,RS=o.ReqStr or 0,RD=o.ReqDex or 0,RI=o.ReqInt or 0,EHP=o.TotalEHP or 0,Spirit=o.SpiritUnreserved or 0}
end
local b=cf({})
-- DUMPKEYS
local ms=build.calcsTab.mainEnv and build.calcsTab.mainEnv.player.mainSkill
io.stderr:write("MAIN ", tostring(ms and ms.activeEffect.grantedEffect.name), " group ", MAIN, "\n")
for i,g in ipairs(build.skillsTab.socketGroupList) do if g.enabled~=false then local t={} for _,ge in ipairs(g.gemList) do t[#t+1]=(ge.gemData and ge.gemData.name or ("?"..tostring(ge.nameSpec))) end io.stderr:write(i," ",table.concat(t,","),"\n") end end

if S.mode=="asc" then
  local function clearAsc() for id,n in pairs(spec.allocNodes) do if n.ascendancyName and not n.isAscendancyStart then n.alloc=false spec.allocNodes[id]=nil end end spec:BuildAllDependsAndPaths() end
  local function nAsc() local k=0 for id,n in pairs(spec.allocNodes) do if n.ascendancyName and not n.isAscendancyStart then k=k+1 end end return k end
  local function ev() calc=build.calcsTab:GetMiscCalculator() return cf({}).S end
  local res={}
  local only=S.ascOnly
  for cid=1,11 do local cl=spec.tree.classes[cid] if cl then
    spec:SelectClass(cid)
    for aid,ac in pairs(spec.curClass.classes) do if aid>0 and (not only or only[ac.name]) then
      spec:SelectAscendClass(aid) clearAsc()
      local base=ev()
      local nots={} for id,n in pairs(spec.nodes) do if n.ascendancyName==ac.name and n.isNotable then local tn=spec.tree.nodes[id] if tn.isMultipleChoiceVariant and tn.options then for _,op in ipairs(tn.options) do nots[#nots+1]={id=id,eff=op.effectId,name=op.name} end else nots[#nots+1]={id=id,name=n.dn} end end end
      local chosen={} local cur=base
      for round=1,4 do local best,bv=nil,cur
        for _,c in ipairs(nots) do if not spec.nodes[c.id].alloc then
          local keep={} for id,m in pairs(spec.allocNodes) do keep[id]=m end
          if c.eff then spec:SwitchVariantNode(c.id,c.eff) end
          spec:AllocNode(spec.nodes[c.id])
          if nAsc()<=8 then local v=ev() if v>bv then best,bv=c,v end end
          for id,m in pairs(spec.allocNodes) do if not keep[id] then m.alloc=false spec.allocNodes[id]=nil end end spec:BuildAllDependsAndPaths()
        end end
        if not best then break end if best.eff then spec:SwitchVariantNode(best.id,best.eff) end spec:AllocNode(spec.nodes[best.id]) chosen[#chosen+1]=best.name cur=bv
      end
      local o=cf({})
      res[#res+1]={cls=cl.name,asc=ac.name,base=base,val=cur,ratio=cur/math.max(base,1e-9),nodes=chosen,rate=o.RATE,mlife=o.MLIFE,rev=o.REV}
      io.stderr:write("ASC ",cl.name,"/",ac.name," ",string.format("%.3f",cur/math.max(base,1e-9))," ",table.concat(chosen,"; "),"\n")
      clearAsc()
    end end
  end end
  table.sort(res,function(a,b) return a.ratio>b.ratio end)
  io.open(S.out,"w"):write(json.encode(res)) return
end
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
