dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"nc")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true build.configTab:BuildModList()
local CRITINC=tonumber(arg and arg[1]) or 0
local spec=build.spec
local function recalc() build.buildFlag=true runCallback("OnFrame") end
recalc()
local function calc(over) local cf=build.calcsTab:GetMiscCalculator() return cf(over or {}) end
local function score(o) return o.IgniteDPS or 0 end
local function defense(o) return (o.Life or 0)+(o.EnergyShield or 0), o.Evasion or 0 end
local function hasDef(node) for _,s in ipairs(node.sd or {}) do if s:find("Life") or s:find("Energy Shield") or s:find("Evasion") or s:find("Resistance") then return true end end return false end
local function used() return (spec:CountAllocNodes()) end
local POINTS=used()
local b0=calc() print("START pts",POINTS,"ign",math.floor(score(b0)),"crit",b0.CritChance,"life+es",defense(b0))
for it=1,25 do
  local b=calc() local bs=score(b)
  -- cheapest removal set
  local bestRem,bestRemLoss=nil,1e18
  for id,node in pairs(spec.allocNodes) do
    if node.type~="ClassStart" and node.type~="AscendClassStart" and not node.ascendancyName and node.type~="Socket" and node.depends and #node.depends<=4 then
      local ok=true local set={} for _,d in ipairs(node.depends) do if hasDef(d) or d.type=="Socket" or d.ascendancyName then ok=false end set[d]=true end
      if ok then local o=calc({removeNodes=set}) local loss=(bs-score(o))/#node.depends if loss<bestRemLoss then bestRemLoss=loss bestRem=node end end
    end
  end
  -- best addition per point (dist<=4)
  local bestAdd,bestGain=nil,-1e18
  for id,node in pairs(spec.nodes) do
    if not node.alloc and node.path and node.pathDist and node.pathDist<=4 and not node.ascendancyName and node.type~="ClassStart" and node.type~="AscendClassStart" and node.type~="Socket" and not node.isOnlyWeaponSet then
      local set={} for _,p in ipairs(node.path) do set[p]=true end
      local o=calc({addNodes=set}) local g=(score(o)-bs)/#node.path if g>bestGain then bestGain=g bestAdd=node end
    end
  end
  if not bestRem or not bestAdd or bestGain<=bestRemLoss*1.02 then print("STOP it",it,"gain/pt",math.floor(bestGain),"loss/pt",math.floor(bestRemLoss)) break end
  local remNames={} for _,d in ipairs(bestRem.depends) do remNames[#remNames+1]=d.dn end
  spec:DeallocNode(bestRem) recalc()
  -- refill freed points greedily
  local guard=0
  while used()<POINTS and guard<10 do guard=guard+1
    local free=POINTS-used() local bb=score(calc()) local ba,bg=nil,-1e18
    for id,node in pairs(spec.nodes) do
      if not node.alloc and node.path and node.pathDist and node.pathDist<=free and not node.ascendancyName and node.type~="ClassStart" and node.type~="AscendClassStart" and node.type~="Socket" and not node.isOnlyWeaponSet then
        local set={} for _,p in ipairs(node.path) do set[p]=true end
        local o=calc({addNodes=set}) local g=(score(o)-bb)/#node.path if g>bg then bg=g ba=node end
      end
    end
    if not ba then break end
    local addNames={} for _,p in ipairs(ba.path) do addNames[#addNames+1]=p.dn end
    spec:AllocNode(ba) recalc()
    print(string.format("it%d -[%s] +[%s]", it, table.concat(remNames,", "), table.concat(addNames,", ")))
    remNames={}
  end
  local o=calc() print("  ign",math.floor(score(o)),"pts",used(),"life+es",defense(o))
end
local o=calc() print("END ign",math.floor(score(o)),"crit",o.CritChance,"life+es",defense(o),"eva",o.Evasion)
local ids={} for id,node in pairs(spec.allocNodes) do if not node.ascendancyName and node.type~="ClassStart" and node.type~="AscendClassStart" then ids[#ids+1]=id end end table.sort(ids)
io.open("/home/claude/screen/noncrit-tree-"..CRITINC..".json","w"):write(json.encode(ids))
