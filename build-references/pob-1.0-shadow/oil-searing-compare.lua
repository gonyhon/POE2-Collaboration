dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a")
local sel=json.decode(io.open("/home/claude/screen/ls_out.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
local SA="Swift Affliction II 20/0  1\n";local CA="Concentrated Area 20/0  1\n";local EA="Elemental Armament II 20/0  1\n";local FA="Fire Attunement 20/0  1\n";local FX="Fire Exposure 20/0  1\n";local SF="Searing Flame III 20/0  1\n";local I3="Ignite III 20/0  1\n";local FM="Fire Mastery 20/0  1\n"
local sets={
 {"A 기본(노출 보조, 노출 없음 설정)", SA..CA..EA..FA..FX, false},
 {"B 기본 + 노출 적용", SA..CA..EA..FA..FX, true},
 {"C 기름 노출, 노출→이글III", SA..CA..EA..FA..SF, true},
 {"D 기름 노출, 노출→화염숙련", SA..CA..EA..FA..FM, true},
 {"E 기름 노출, 노출→점화III", SA..CA..EA..FA..I3, true},
 {"F 노출 보조 유지, 조율→이글III", SA..CA..EA..SF..FX, true},
 {"G 기름 노출, 노출→이글III, 범위집중→화염숙련", SA..FM..EA..FA..SF, true},
}
for _,s in ipairs(sets) do
  loadBuildFromXML(x,"v4")
  build.configTab.input.conditionEnemyFireExposure=s[3] build.configTab:BuildModList()
  build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\n"..s[2])
  build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput
  local gl={} for _,g in ipairs(build.skillsTab.socketGroupList[#build.skillsTab.socketGroupList].gemList) do gl[#gl+1]=(g.gemData and g.gemData.name or "?") end
  print("S", s[1], string.format("hit=%.0f ign=%.0f score065=%.0f score255=%.0f", o.AverageDamage, o.IgniteDPS or 0, 0.65*o.AverageDamage+(o.IgniteDPS or 0), 2.55*o.AverageDamage+(o.IgniteDPS or 0)), #gl)
end
