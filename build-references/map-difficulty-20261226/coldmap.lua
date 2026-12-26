dofile("/home/claude/screen/base.lua")
loadBuildFromXML(io.open("/home/claude/screen/A_cold_tree.xml"):read("*a"),"c")
local G=build.skillsTab.socketGroupList
local function run(boss,lvl,res,curse,grp,mark)
  local c=build.configTab.input c.enemyIsBoss=boss c.enemyLevel=lvl c.enemyColdResist=res
  build.configTab:BuildModList()
  if curse then build.configTab.enemyModList:NewMod("CurseEffectOnSelf","MORE",-curse,"MapMod") end
  G[4].enabled=mark
  build.mainSocketGroup=grp build.buildFlag=true runCallback("OnFrame")
  local o=build.calcsTab.mainOutput return o.TotalDPS or 0, o
end
for _,grp in ipairs({1,2}) do
 local base=run("None",79,0,nil,grp,true)
 for _,s in ipairs({{"None",79,0,nil,true},{"None",80,0,nil,true},{"None",80,40,nil,true},{"None",80,0,nil,false},{"Boss",80,30,nil,true},{"Boss",80,30,nil,false},{"Boss",80,70,nil,true},{"Boss",80,70,50,true},{"Pinnacle",84,50,nil,true}}) do
  local d=run(s[1],s[2],s[3],s[4],grp,s[5])
  print(G[grp].gemList[1].nameSpec, s[1],s[2],"res"..s[3], s[4] and "curse-"..s[4] or "", s[5] and "mark" or "nomark", math.floor(d), string.format("%+.1f%%",100*(d/base-1)))
 end
end
local _,o=run("None",79,0,nil,2,true)
for k,v in pairs(o) do if type(v)=="number" and (k:find("Freeze") or k:find("Pen") or k:find("ColdEffMult")) then print(k,v) end end
