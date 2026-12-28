dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local N=tonumber(arg and arg[1]) or 93
local SKIP=(arg and arg[2])=="skip"
local base=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local asc={1894,27091,36668,38263,45406,56451,58418}
local t={} for _,v in ipairs(asc) do t[#t+1]=tostring(v) end
local x=base:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"pre")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local c=build.configTab.input c.enemyIsBoss="Boss" c.enemyLevel=72 c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"Lev")
local spec=build.spec
local function recalc() build.buildFlag=true runCallback("OnFrame") end
local function excluded(nd)
  if nd.type=="Socket" or nd.isJewelSocket then return true end
  for _,s in ipairs(nd.sd or {}) do if s:find("increased Evasion and Energy Shield") or s:find("increased Energy Shield") or s:find("Critical Damage Bonus") then return true end end
  return false end
local ord=json.decode(io.open("/home/claude/poe2-collaboration/build-references/passive-tree-1.0/order-fire-trap-oil-v9-lv90.json"):read("*a")).order
recalc()
for _,id in ipairs(ord) do
  local nd=spec.nodes[tonumber(id)]
  if nd and not nd.alloc and not (SKIP and excluded(nd)) then
    if nd.path and (spec:CountAllocNodes())+#nd.path<=N then spec:AllocNode(nd) end
  end
  if spec:CountAllocNodes()>=N then break end
end
recalc()
local o=build.calcsTab.mainOutput
local cd=0 for id,nd in pairs(spec.allocNodes) do for _,s in ipairs(nd.sd or {}) do local m=s:match("(%d+)%% increased Cooldown Recovery Rate") if m and (s:find("Trap") or s:find("Hazard")) then cd=cd+tonumber(m) end end end
print("PREFIX",SKIP and "skip" or "plain","pts",spec:CountAllocNodes(),"ign",math.floor(o.IgniteDPS or 0),"life",o.Life,"es",o.EnergyShield,"eva",o.Evasion,"cdr",cd)
local ids={} for id,nd in pairs(spec.allocNodes) do if not nd.ascendancyName and nd.type~="ClassStart" and nd.type~="AscendClassStart" then ids[#ids+1]=id end end table.sort(ids)
io.open("/home/claude/screen/lev-prefix-"..N..(SKIP and "-skip" or "")..".json","w"):write(json.encode(ids))
