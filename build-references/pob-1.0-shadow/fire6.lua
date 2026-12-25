dofile("/home/claude/screen/base.lua")
local A="Swift Affliction II 20/0  1\n"; local C="Concentrated Area 20/0  1\n"; local E="Elemental Armament II 20/0  1\n"; local F="Fire Attunement 20/0  1\n"; local X="Fire Exposure 20/0  1\n"
local sets={
 {"기본5", "Fire Trap 19/20  1\n"..A..C..E..F..X, nil},
 {"조율→재무장II", "Fire Trap 19/20  1\n"..A..C..E.."Rearm II 20/0  1\n"..X, nil},
 {"노출→재무장II", "Fire Trap 19/20  1\n"..A..C..E..F.."Rearm II 20/0  1\n", nil},
 {"고통격화→재무장II", "Fire Trap 19/20  1\n".."Rearm II 20/0  1\n"..C..E..F..X, nil},
 {"기본5+원소약화(신성모독)", "Fire Trap 19/20  1\n"..A..C..E..F..X, "Elemental Weakness 20/0  1\nBlasphemy 20/0  1"},
 {"기본5+원소약화+재무장II(조율 대신)", "Fire Trap 19/20  1\n"..A..C..E.."Rearm II 20/0  1\n"..X, "Elemental Weakness 20/0  1\nBlasphemy 20/0  1"},
}
for _,s in ipairs(sets) do
  loadBuildFromXML(io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"),"b")
  if s[3] then build.skillsTab:PasteSocketGroup(s[3]) end
  build.skillsTab:PasteSocketGroup(s[2])
  build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput
  local gl={} for _,g in ipairs(build.skillsTab.socketGroupList[#build.skillsTab.socketGroupList].gemList) do gl[#gl+1]=(g.gemData and g.gemData.name or ("?"..(g.nameSpec or ""))) end
  print("S", s[1], string.format("hit=%.0f ign=%.0f rearm=%s", o.AverageDamage or 0, o.IgniteDPS or 0, tostring(o.HazardRearmChance)), table.concat(gl,","))
end
