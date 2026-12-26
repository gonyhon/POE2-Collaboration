dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
local FT="Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1"
local sets={
 {"base",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1"}},
 {"+Blas EW",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Blasphemy 20/0  1\nElemental Weakness 20/0  1"}},
 {"+Conflux",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Elemental Conflux 20/0  1"}},
 {"+Blas EW +Conflux",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Blasphemy 20/0  1\nElemental Weakness 20/0  1","Elemental Conflux 20/0  1"}},
 {"+Blas EW +FrostBomb",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Blasphemy 20/0  1\nElemental Weakness 20/0  1","Frost Bomb 20/0  1"}},
 {"+Blas EW +Sniper",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Blasphemy 20/0  1\nElemental Weakness 20/0  1","Sniper's Mark 20/0  1"}},
 {"noHoA noOP",{}},
 {"OP only",{"Overwhelming Presence 20/0  1"}},
 {"+Blas TC",{"Herald of Ash 20/0  1\nMagnified Area II 20/0  1","Overwhelming Presence 20/0  1","Blasphemy 20/0  1\nTemporal Chains 20/0  1"}},
}
local n0=#build.skillsTab.socketGroupList
for _,s in ipairs(sets) do
  while #build.skillsTab.socketGroupList>n0 do table.remove(build.skillsTab.socketGroupList) end
  build.skillsTab:PasteSocketGroup(FT) local gi=#build.skillsTab.socketGroupList
  for _,g in ipairs(s[2]) do build.skillsTab:PasteSocketGroup(g) end
  build.mainSocketGroup=gi build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput
  print(string.format("%-22s ign=%.0f hit=%.0f spirit=%s reserved=%s", s[1], o.IgniteDPS, o.AverageDamage, tostring(o.Spirit), tostring(o.SpiritReserved or o.ReservedSpirit)))
end
