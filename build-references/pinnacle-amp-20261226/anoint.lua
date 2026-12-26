dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 20/0  1\nMagnified Area II 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local cf,b=build.calcsTab:GetMiscCalculator()
local res={}
for id,n in pairs(build.spec.nodes) do
  if not n.alloc and (n.type=="Notable") and not n.ascendancyName and n.recipe then
    local o=cf({addNodes={[n]=true}})
    res[#res+1]={n.dn,(o.IgniteDPS/b.IgniteDPS-1)*100,(o.AverageDamage/b.AverageDamage-1)*100,table.concat(n.sd or {}," / ")}
  end
end
table.sort(res,function(a,b) return a[2]>b[2] end)
print(string.format("BASE ign=%.0f",b.IgniteDPS))
for i=1,20 do local r=res[i] print(string.format("%-28s ign%+.1f%% hit%+.1f%% | %s",r[1],r[2],r[3],r[4]:sub(1,110))) end
