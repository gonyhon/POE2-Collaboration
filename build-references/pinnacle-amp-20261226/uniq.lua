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
local o0=build.calcsTab.mainOutput local B=o0.IgniteDPS local D=o0.Life+o0.EnergyShield
local jslot=nil for name,_ in pairs(build.itemsTab.slots) do if name:find("Jewel") and not jslot then local s=build.itemsTab.slots[name] if s.nodeId and build.spec.allocNodes[s.nodeId] then jslot=name end end end
local map={Helmet="Helmet",Gloves="Gloves",Boots="Boots",["Body Armour"]="Body Armour",Amulet="Amulet",Ring="Ring 1",Belt="Belt",Jewel=jslot}
local res={} local cnt,typ=0,{}
for _,list in pairs(data.uniques) do for _,raw in ipairs(list) do
  local ok,item=pcall(function() build.itemsTab:CreateDisplayItemFromRaw("Rarity: UNIQUE\n"..raw) return build.itemsTab.displayItem end)
  if ok and item and item.base then cnt=cnt+1 typ[item.base.type]=(typ[item.base.type] or 0)+1
    local slot=map[item.base.type] or (item.base.type=="Trap" and "Weapon 1") or nil
    if slot then
      local ok2,o=pcall(function()
        local cf=build.calcsTab:GetMiscCalculator() 
        item:BuildModList() return cf({repSlotName=slot, repItem=item})
      end)
      if not ok2 and (DBG or 0)<3 then DBG=(DBG or 0)+1 print("ERR",tostring(o)) end
      if ok2 and o and o.IgniteDPS then res[#res+1]={item.title or item.name, slot, (o.IgniteDPS/B-1)*100, (o.Life+o.EnergyShield)-D} end
    end
  end
end end
print("items",cnt) for k,v in pairs(typ) do io.write(k,"=",v," ") end print()
table.sort(res,function(a,b) return a[3]>b[3] end)
print("BASE",B,D,jslot)
for i=1,35 do local r=res[i] if r then print(string.format("%-30s %-12s ign%+.1f%% def%+d",r[1],r[2],r[3],r[4])) end end
