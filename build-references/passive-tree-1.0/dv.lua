dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local function load(nodes)
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local t={} for _,v in ipairs(nodes) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s") local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
local function rep(slot,base,fix) local it=build.itemsTab.items[build.itemsTab.slots[slot].selItemId] local raw=it.raw:gsub("\n[^\n]*\n(Quality)", "\n"..base.."\n%1",1) if fix then raw=raw:gsub("increased Energy Shield","increased Evasion and Energy Shield") end build.itemsTab:CreateDisplayItemFromRaw(raw) local ni=build.itemsTab.displayItem build.itemsTab:AddDisplayItem() build.itemsTab.slots[slot]:SetSelItemId(ni.id) end
rep("Helmet","Brigand Mask",true) rep("Body Armour","Sleek Jacket",false) rep("Boots","Wanderer Shoes",false) build.itemsTab:PopulateSlots()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1")
build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMagnified Area II 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
end
local function evalv(name,nodes)
  load(nodes) local n=#build.skillsTab.socketGroupList
  build.mainSocketGroup=n-1 build.buildFlag=true runCallback("OnFrame") local conc=build.calcsTab.mainOutput.AverageDamage
  build.mainSocketGroup=n build.buildFlag=true runCallback("OnFrame") local o=build.calcsTab.mainOutput
  local cnt=0 for _,nn in pairs(build.spec.allocNodes) do if not nn.ascendancyName and nn.type~="ClassStart" then cnt=cnt+1 end end
  print(string.format("%-6s pts=%d ign=%.0f conc=%.0f EHP=%.0f evade=%s eva=%d es=%d life=%d phMaxHit=%.0f", name, cnt, o.IgniteDPS, conc, o.TotalEHP, tostring(o.EvadeChance), o.Evasion, o.EnergyShield, o.Life, o.PhysicalMaximumHitTaken or 0))
end
local v7=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a"))
local function mod(base,rem,add) local s={} for _,v in ipairs(base) do s[v]=true end for _,v in ipairs(rem) do s[v]=nil end for _,v in ipairs(add) do s[v]=true end local o={} for k in pairs(s) do o[#o+1]=k end return o end
evalv("v7",v7)
local V1=mod(v7,{28835,56847,36499},{17367,62841,12761}) evalv("V1",V1)
local V2=mod(V1,{21486,39192},{48343,57906}) evalv("V2",V2)
evalv("V3",json.decode(io.open("/home/claude/screen/d_0.5.json"):read("*a")))
