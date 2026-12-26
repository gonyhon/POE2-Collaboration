dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList
local function run(boss,res,exp)
  local c=build.configTab.input c.enemyIsBoss=boss c.enemyFireResist=res c.conditionEnemyFireExposure=exp c.conditionEnemyIgnited=true
  build.configTab:BuildModList() build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput local e=build.calcsTab.mainEnv.enemyDB
  return o.IgniteDPS, o.AverageDamage, e:Sum("BASE",nil,"FireResist")
end
for _,b in ipairs({"Pinnacle"}) do for _,r in ipairs({30,-30}) do for _,ex in ipairs({false}) do
  local ig,h,er=run(b, r~="nil" and r or nil, ex)
  print(string.format("%s res=%s exp=%s -> ign=%.0f hit=%.0f enemyFireResBase=%s",b,tostring(r),tostring(ex),ig,h,tostring(er)))
end end end
