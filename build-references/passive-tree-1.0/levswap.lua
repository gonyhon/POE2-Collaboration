dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local N=93
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/screen/lev-prefix-93.json"):read("*a"))
local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"swap")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local c=build.configTab.input c.enemyIsBoss="Boss" c.enemyLevel=72 c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"Lev")
local spec=build.spec
local function recalc() build.buildFlag=true runCallback("OnFrame") end
recalc()
local function calc(over) local cf=build.calcsTab:GetMiscCalculator() return cf(over or {}) end
local function gearDep(nd)
  if nd.type=="Socket" or nd.isJewelSocket then return "jewel" end
  for _,s in ipairs(nd.sd or {}) do if s:find("increased Evasion and Energy Shield") or s:find("increased Energy Shield") or s:find("increased Evasion Rating") then return "esev" end end
  return nil end
local function cdr(set) local v=0 for nd in pairs(set) do for _,s in ipairs(nd.sd or {}) do local m=s:match("(%d+)%% increased Cooldown Recovery Rate") if m and (s:find("Trap") or s:find("Hazard")) then v=v+tonumber(m) end end end return v end
local function allocSet() local s={} for id,nd in pairs(spec.allocNodes) do s[nd]=true end return s end
-- leveling scoring: life full, ES 0.3 (leveling gear has little base ES), cdr value
local function S(o,cd) return math.log(math.max(1,o.IgniteDPS or 0)) + math.log((o.Life or 0)+0.3*(o.EnergyShield or 0)) + 0.42*math.log(1+cd/126) end
-- list gear-dependent allocated
local dep={} for id,nd in pairs(spec.allocNodes) do local g=gearDep(nd) if g and not nd.ascendancyName then dep[#dep+1]=nd.dn.."("..g..")" end end
print("GEARDEP", table.concat(dep,", "))
local removedLog={}
for it=1,12 do
  local b=calc() local cd=cdr(allocSet()) local bs=S(b,cd)
  -- removal candidates: gear-dependent nodes whose depends are all gear-dependent or plain small path (<=3)
  local bestR,bestRS=nil,-1e18
  for id,nd in pairs(spec.allocNodes) do
    if gearDep(nd) and not nd.ascendancyName and nd.depends and #nd.depends<=4 then
      local set={} for _,d in ipairs(nd.depends) do set[d]=true end
      local o=calc({removeNodes=set}) local sc=S(o,cd-cdr(set))
      local per=(bs-sc)/#nd.depends
      if -per>bestRS then bestRS=-per bestR=nd end
    end
  end
  if not bestR then break end
  -- tentatively remove and refill, keep if score improves
  local before=bs
  local snapshot={} for id in pairs(spec.allocNodes) do snapshot[#snapshot+1]=id end
  local names={} for _,d in ipairs(bestR.depends) do names[#names+1]=d.dn end
  spec:DeallocNode(bestR) recalc()
  local added={}
  local guard=0
  while spec:CountAllocNodes()<N and guard<8 do guard=guard+1
    local free=N-spec:CountAllocNodes() local bb=calc() local cc=cdr(allocSet()) local bbs=S(bb,cc)
    local ba,bg=nil,-1e18
    for id,nd in pairs(spec.nodes) do
      if not nd.alloc and nd.path and nd.pathDist and nd.pathDist<=free and not nd.ascendancyName and nd.type~="ClassStart" and nd.type~="AscendClassStart" and not nd.isOnlyWeaponSet and not gearDep(nd) then
        local set={} for _,p in ipairs(nd.path) do set[p]=true end
        local o=calc({addNodes=set}) local g=(S(o,cc+cdr(set))-bbs)/#nd.path if g>bg then bg=g ba=nd end
      end
    end
    if not ba then break end
    for _,p in ipairs(ba.path) do added[#added+1]=p.dn end
    spec:AllocNode(ba) recalc()
  end
  local after=S(calc(),cdr(allocSet()))
  if after>before+0.002 then print(string.format("it%d -[%s] +[%s] score %+.3f", it, table.concat(names,", "), table.concat(added,", "), after-before))
  else
    -- revert
    local t2={} for _,id in ipairs(snapshot) do t2[#t2+1]=tostring(id) end
    spec:ImportFromNodeList(spec.curClassId, spec.curAscendClassId, spec.curSecondaryAscendClassId or 0, snapshot, {}, {}, {})
    recalc() print("it"..it.." no gain for "..bestR.dn.."; stop") break
  end
end
local o=calc()
print("END pts",spec:CountAllocNodes(),"ign",math.floor(o.IgniteDPS or 0),"life",o.Life,"es",o.EnergyShield,"eva",o.Evasion,"cdr",cdr(allocSet()),"str/dex/int",o.Str,o.Dex,o.Int)
local ids={} for id,nd in pairs(spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" and nd.type~="AscendClassStart" then ids[#ids+1]=id end end table.sort(ids)
io.open("/home/claude/screen/lev-swap-93.json","w"):write(json.encode(ids))
