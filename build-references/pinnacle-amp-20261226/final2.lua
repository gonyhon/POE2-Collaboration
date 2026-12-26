dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
local LT=nil for id,n in pairs(build.spec.nodes) do if n.dn=="Lasting Trauma" then LT=n end end
local function run(res,groups,anoint)
  local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=res c.conditionEnemyIgnited=true build.configTab:BuildModList()
  local n0=#build.skillsTab.socketGroupList
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1") local gi=#build.skillsTab.socketGroupList
  for _,g in ipairs(groups) do build.skillsTab:PasteSocketGroup(g) end
  build.mainSocketGroup=gi build.buildFlag=true runCallback("OnFrame")
  local cf,b=build.calcsTab:GetMiscCalculator() local o=anoint and cf({addNodes={[LT]=true}}) or b
  while #build.skillsTab.socketGroupList>n0 do table.remove(build.skillsTab.socketGroupList) end
  return o.IgniteDPS
end
local HoA="Herald of Ash 20/0  1\nMagnified Area II 20/0  1" local BL="Blasphemy 20/0  1\nElemental Weakness 20/0  1" local CF="Elemental Conflux 20/0  1"
local EW="Elemental Weakness 20/0  1" local FB="Frost Bomb 20/0  1" local SM="Sniper's Mark 20/0  1"
for _,b in ipairs({{"Ash",30,5.04e6}}) do
 for _,s in ipairs({{"HoA",{HoA}},{"HoA+castEW",{HoA,EW}},{"HoA+BlasEW",{HoA,BL}},{"HoA+castEW+Conflux",{HoA,EW,CF}},{"HoA+castEW+FrostBomb",{HoA,EW,FB}},{"HoA+BlasEW+FrostBomb",{HoA,BL,FB}},{"HoA+BlasEW+Conflux+FrostBomb",{HoA,BL,CF,FB}},{"HoA+castEW+Conflux+FrostBomb",{HoA,EW,CF,FB}}}) do
  local ig=run(b[2],s[2],false) print(string.format("%s %-34s ign=%.0f  kill=%.0fs", b[1], s[1], ig, b[3]/ig))
 end end
