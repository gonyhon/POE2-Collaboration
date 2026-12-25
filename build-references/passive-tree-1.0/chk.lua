dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/screen/ls_out.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"ls")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nSwift Affliction II 20/0  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nFire Exposure 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local o=build.calcsTab.mainOutput; local m=o.MainHand or {}
print("R", o.AverageDamage, o.IgniteDPS, "crit",m.CritChance, "critmult", m.CritMultiplier, "life",o.Life,"es",o.EnergyShield)
local cf=build.calcsTab:GetMiscCalculator()
local rows={}
for id,n in pairs(build.spec.allocNodes) do if not n.ascendancyName and n.type~="ClassStart" then local r=cf({removeNodes={[n]=true}}); rows[#rows+1]={n.dn,(o.AverageDamage-r.AverageDamage)/o.AverageDamage*100,((o.IgniteDPS or 0)-(r.IgniteDPS or 0))/o.IgniteDPS*100, table.concat(n.sd or {},"; ")} end end
table.sort(rows,function(a,b) return a[3]>b[3] end)
for i=1,14 do local r=rows[i]; print("N", r[1], string.format("hit%.1f ign%.1f",r[2],r[3]), r[4]:sub(1,90)) end
