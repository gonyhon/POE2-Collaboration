dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/screen/ls_out.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"v4")
build.configTab.input.conditionEnemyFireExposure=true build.configTab:BuildModList()
local MODE=os.getenv("MODE") or "ft"
local raw=[[Rarity: RARE
Rage Core
Trarthan Cannon
Quality: 20
Item Level: 68
Implicits: 2
Cannot load or fire Ammunition
35% increased Cooldown Recovery Rate for Grenade Skills
Adds 41 to 63 Physical Damage
Adds 4 to 49 Lightning Damage
169% increased Physical Damage
Grenade Skills have +1 Cooldown Use
+3 to Level of all Projectile Skills
]]
if MODE=="og" then
  build.itemsTab:CreateDisplayItemFromRaw(raw) local it=build.itemsTab.displayItem build.itemsTab:AddDisplayItem()
  build.itemsTab.slots["Weapon 1"]:SetSelItemId(it.id) build.itemsTab:PopulateSlots()
  build.skillsTab:PasteSocketGroup("Oil Grenade 19/20  1\nAdhesive Grenades II 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nConcentrated Area 20/0  1\nFire Mastery 20/0  1")
else
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
end
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local sg=build.skillsTab.socketGroupList[build.mainSocketGroup]
local ms=build.calcsTab.mainEnv.player.mainSkill
local names={} for _,g in ipairs(sg.gemList) do names[#names+1]=(g.gemData and g.gemData.name or g.nameSpec).."("..tostring(g.enabled)..")" end
local cf,base=build.calcsTab:GetMiscCalculator()
local function pick(o) local m=o.MainHand or {} return {hit=o.AverageDamage or 0, ign=o.IgniteDPS or 0, fire=m.FireHitAverage or 0, life=o.Life or 0, es=o.EnergyShield or 0, str=o.Str or 0,dex=o.Dex or 0,int=o.Int or 0, crit=m.CritChance or 0, igdur=o.IgniteDuration or 0} end
local res={mode=MODE, gems=names, skill=ms.activeEffect.grantedEffect.name, base=pick(base), rem={}, add={}}
local spec=build.spec
for id,n in pairs(spec.nodes) do
  if n.type~="ClassStart" and not n.ascendancyName and n.type~="Mastery" and n.dn then
    if n.alloc then
      local r={} r[n]=true for _,d in ipairs(n.depends or {}) do r[d]=true end
      local o=cf({removeNodes=r}) local p=pick(o) p.name=n.dn p.k=0 for _ in pairs(r) do p.k=p.k+1 end p.sd=table.concat(n.sd or {}," / ") res.rem[tostring(id)]=p
    elseif n.path and #n.path>0 and #n.path<=6 then
      local a={} for _,pn in ipairs(n.path) do a[pn]=true end
      local o=cf({addNodes=a}) local p=pick(o) p.name=n.dn p.k=#n.path p.sd=table.concat(n.sd or {}," / ") p.notable=(n.type=="Notable" or n.type=="Keystone") res.add[tostring(id)]=p
    end
  end
end
local f=io.open("/home/claude/screen/recheck_"..MODE..".json","w") f:write(json.encode(res)) f:close()
print(MODE, res.skill, table.concat(names,", "), json.encode(res.base))
