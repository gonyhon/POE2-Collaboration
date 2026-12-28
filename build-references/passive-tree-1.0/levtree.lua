dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local N=tonumber(arg and arg[1]) or 93
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
-- start with only ascendancy nodes
local asc={1894,27091,36668,38263,45406,56451,58418}
local t={} for _,v in ipairs(asc) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"lev")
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
local function cdr(nodes) local v=0 for nd in pairs(nodes) do for _,s in ipairs(nd.sd or {}) do local m=s:match("(%d+)%% increased Cooldown Recovery Rate") if m and (s:find("Trap") or s:find("Hazard")) then v=v+tonumber(m) end end end return v end
local function excluded(nd)
  if nd.type=="Socket" or nd.isJewelSocket then return true end
  for _,s in ipairs(nd.sd or {}) do
    if s:find("increased Evasion and Energy Shield") or s:find("increased Energy Shield") or s:find("increased maximum Energy Shield") or s:find("Critical Damage Bonus") then return true end
  end
  return false
end
local function S(o,extraCdr) local ehp=(o.Life or 0)+(o.EnergyShield or 0)
  return math.log(math.max(1,o.IgniteDPS or 0)) + 1.0*math.log(math.max(1,ehp)) + 0.42*math.log(1+(extraCdr or 0)/126) end
local function curCdr() local set={} for id,nd in pairs(spec.allocNodes) do set[nd]=true end return cdr(set) end
local function used() return (spec:CountAllocNodes()) end
-- greedy growth
local log={}
while used()<N do
  local free=N-used() local b=calc() local cc=curCdr() local bs=S(b,cc)
  local best,bg=nil,-1e18
  for id,nd in pairs(spec.nodes) do
    if not nd.alloc and nd.path and nd.pathDist and nd.pathDist<=math.min(free,6) and not nd.ascendancyName and nd.type~="ClassStart" and nd.type~="AscendClassStart" and not nd.isOnlyWeaponSet and not excluded(nd) then
      local set={} local bad=false for _,p in ipairs(nd.path) do set[p]=true if excluded(p) and p.type=="Socket" then bad=true end end
      if not bad then local o=calc({addNodes=set}) local g=(S(o,cc+cdr(set))-bs)/#nd.path if g>bg then bg=g best=nd end end
    end
  end
  if not best then break end
  local names={} for _,p in ipairs(best.path) do names[#names+1]=p.dn end
  spec:AllocNode(best) recalc()
  log[#log+1]=string.format("%3d %s", used(), table.concat(names," > "))
end
for _,l in ipairs(log) do print(l) end
local o=calc()
print("END pts",used(),"ign",math.floor(o.IgniteDPS or 0),"life",o.Life,"es",o.EnergyShield,"eva",o.Evasion,"cdr",curCdr(),"str/dex/int",o.Str,o.Dex,o.Int)
local ids={} for id,nd in pairs(spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" and nd.type~="AscendClassStart" then ids[#ids+1]=id end end table.sort(ids)
io.open("/home/claude/screen/lev-tree-"..N..".json","w"):write(json.encode(ids))
