dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
loadBuildFromXML(io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"),"b")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local calcFunc, base = build.calcsTab:GetMiscCalculator()
local function pick(o) return {hit=o.AverageDamage or 0, ign=o.IgniteDPS or 0, life=o.Life or 0, es=o.EnergyShield or 0, int=o.Int or 0, str=o.Str or 0, dex=o.Dex or 0} end
local res={base=pick(base), add={}, rem={}}
local spec=build.spec
for id,node in pairs(spec.nodes) do
  if node.type~="ClassStart" and not node.ascendancyName and node.type~="Mastery" then
    if node.alloc then
      local o=calcFunc({removeNodes={[node]=true}}) res.rem[tostring(id)]=pick(o)
    else
      local o=calcFunc({addNodes={[node]=true}}) res.add[tostring(id)]=pick(o)
    end
  end
end
local f=io.open("/home/claude/screen/marg.json","w") f:write(json.encode(res)) f:close()
print("done")
