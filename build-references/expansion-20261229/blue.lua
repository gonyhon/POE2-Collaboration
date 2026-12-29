dofile("/home/claude/screen/base.lua")
loadBuildFromXML(io.open("/home/claude/screen/A_cold_tree.xml"):read("*a"),"c")
local G=build.skillsTab.socketGroupList
local function setup(boss,lvl,cres,fres)
 local c=build.configTab.input c.enemyIsBoss=boss c.enemyLevel=lvl c.enemyColdResist=cres c.enemyFireResist=fres c.conditionEnemyFrozen=nil
 build.configTab:BuildModList() build.buildFlag=true runCallback("OnFrame")
end
local raw=[[Rarity: UNIQUE
Blueflame Bracers
Goldcast Cuffs
Implicits: 1
Grants Skill: Level 20 Frostflame
140% increased Armour and Energy Shield
100% of Fire Damage Converted to Cold Damage
+25% to Fire Resistance
+25% to Cold Resistance
Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes]]
build.itemsTab:CreateDisplayItemFromRaw(raw) local blue=build.itemsTab.displayItem blue:BuildModList()
for _,sc in ipairs({{"None",79,0,0,"map normal"},{"Boss",80,30,30,"map boss"},{"Pinnacle",82,30,-30,"Arbiter(c30,f-30)"},{"Pinnacle",82,30,0,"Arbiter(c30,f0)"}}) do
 for _,grp in ipairs({1,2}) do
  build.mainSocketGroup=grp setup(sc[1],sc[2],sc[3],sc[4])
  local cf=build.calcsTab:GetMiscCalculator()
  local a=cf({}) local b=cf({repSlotName="Gloves",repItem=blue})
  print(string.format("%-18s %-16s base hit %.0f ign %.0f | blue hit %.0f ign %.0f ignChance %.1f%% | total %+.1f%%  life %d->%d ES %d->%d",
   sc[5], G[grp].gemList[1].nameSpec, a.TotalDPS or 0, a.IgniteDPS or 0, b.TotalDPS or 0, b.IgniteDPS or 0, (b.IgniteChance or 0), 100*(((b.TotalDPS or 0)+(b.IgniteDPS or 0))/((a.TotalDPS or 0)+(a.IgniteDPS or 0))-1), a.Life,b.Life,a.EnergyShield,b.EnergyShield))
 end
end
