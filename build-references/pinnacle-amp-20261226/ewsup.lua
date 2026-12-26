dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 20/0  1\nMagnified Area II 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
local FTI=#build.skillsTab.socketGroupList
local function ev(sups)
  local s="Elemental Weakness 20/0  1" for _,n in ipairs(sups) do s=s.."\n"..n.." 20/0  1" end
  build.skillsTab:PasteSocketGroup(s) local ei=#build.skillsTab.socketGroupList
  build.mainSocketGroup=FTI build.buildFlag=true local ok=pcall(function() runCallback("OnFrame") end)
  local ig=ok and build.calcsTab.mainOutput.IgniteDPS or -1
  build.mainSocketGroup=ei build.buildFlag=true local ok2=pcall(function() runCallback("OnFrame") end)
  local o=build.calcsTab.mainOutput local ms=build.calcsTab.mainEnv.player.mainSkill
  local n=0 for _ in ipairs(ms and ms.effectList or {}) do n=n+1 end
  local dur=o.Duration or 0 local area=o.AreaOfEffectRadiusMetres or o.AreaOfEffectRadius or 0 local cast=o.Speed or 0
  table.remove(build.skillsTab.socketGroupList,ei)
  return ig,dur,area,cast,n
end
local b,d0,a0,c0,n0=ev({}) print(string.format("BASE ign=%.0f dur=%.2f area=%s cast=%.2f eff=%d",b,d0,tostring(a0),c0,n0))
local res={}
for id,g in pairs(data.gems) do if g.grantedEffect and g.grantedEffect.support and not g.name:find("Lesser") then
  local ig,d,a,cs,n=ev({g.name})
  if n>n0 and (math.abs(ig-b)>b*0.003 or math.abs(d-d0)>0.01 or a~=a0 or math.abs(cs-c0)>0.01) then res[#res+1]={g.name,ig,d,a,cs} end
end end
table.sort(res,function(p,q) return p[2]>q[2] end)
for _,r in ipairs(res) do print(string.format("%-28s ign%+.1f%% dur=%.2f area=%s cast=%.2f",r[1],100*(r[2]/b-1),r[3],tostring(r[4]),r[5])) end
