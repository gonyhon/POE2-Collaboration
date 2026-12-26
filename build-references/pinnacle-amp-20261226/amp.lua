dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local MODE=os.getenv("MODE") or "sup"
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/c_v7.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyFireResist=30 c.conditionEnemyIgnited=true build.configTab:BuildModList()
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 20/0  1\nMagnified Area II 20/0  1")
build.skillsTab:PasteSocketGroup("Overwhelming Presence 20/0  1")
local BASE={"Concentrated Area","Elemental Armament II","Fire Attunement","Searing Flame III","Swift Affliction II"}
local function ft(sups,extra)
  local s="Fire Trap 19/20  1" for _,n in ipairs(sups) do s=s.."\n"..n.." 20/0  1" end
  build.skillsTab:PasteSocketGroup(s) local gi=#build.skillsTab.socketGroupList
  local ei if extra then build.skillsTab:PasteSocketGroup(extra) ei=#build.skillsTab.socketGroupList end
  build.mainSocketGroup=gi build.buildFlag=true local ok=pcall(function() runCallback("OnFrame") end)
  local o=build.calcsTab.mainOutput local v=ok and (o.IgniteDPS or 0) or -1 local h=ok and (o.AverageDamage or 0) or -1
  local ms=build.calcsTab.mainEnv and build.calcsTab.mainEnv.player.mainSkill
  local nsup=0 if ok and ms then for _,eff in ipairs(ms.effectList or {}) do nsup=nsup+1 end end
  if ei then table.remove(build.skillsTab.socketGroupList,ei) end
  table.remove(build.skillsTab.socketGroupList,gi)
  return v,h,nsup
end
local b0,h0,n0=ft(BASE) print(string.format("BASE ign=%.0f hit=%.0f effects=%d",b0,h0,n0))
local res={}
if MODE=="sup" then
  for id,g in pairs(data.gems) do
    if g.grantedEffect and g.grantedEffect.support and not g.name:find("Lesser") then
      local inbase=false for _,n in ipairs(BASE) do if n==g.name then inbase=true end end
      if not inbase then
        local best,bi,bh=-1,0,0
        for i=1,5 do local s={} for j,n in ipairs(BASE) do s[j]=(j==i) and g.name or n end
          local v,h,ns=ft(s) if ns==n0 and v>best then best=v bi=i bh=h end end
        if best>0 then res[#res+1]={g.name,best,bi,bh} end
      end
    end
  end
else
  for id,g in pairs(data.gems) do
    if g.grantedEffect and not g.grantedEffect.support then
      local v,h=ft(BASE, g.name.." 20/0  1")
      if v>0 and math.abs(v-b0)>b0*0.005 then res[#res+1]={g.name,v,0,h} end
    end
  end
end
table.sort(res,function(a,b) return a[2]>b[2] end)
for i=1,math.min(40,#res) do local r=res[i] print(string.format("%-34s ign=%.0f (%+.1f%%) slot=%d hit=%.0f",r[1],r[2],100*(r[2]/b0-1),r[3],r[4])) end
