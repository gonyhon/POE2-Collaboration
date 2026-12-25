dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local W=0.3; local DEFMIN=tonumber(os.getenv("DEFMIN") or 4500); local PEN=tonumber(os.getenv("PEN") or 30)
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open("/home/claude/screen/ls_out.json"):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end; x=x:gsub("(<Spec [^>]-nodes=\")[^\"]*\"", function(a) return a..table.concat(t,",").."\"" end); loadBuildFromXML(x,"v4"); build.configTab.input.conditionEnemyFireExposure=true build.configTab:BuildModList()
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.mainSocketGroup=#build.skillsTab.socketGroupList build.buildFlag=true runCallback("OnFrame")
local spec=build.spec
local S0=W*build.calcsTab.mainOutput.AverageDamage+build.calcsTab.mainOutput.IgniteDPS
local function locked(n)
  if n.type=="ClassStart" or n.ascendancyName or n.type=="Mastery" then return true end
  if n.isJewelSocket or n.type=="Socket" then return true end
  for _,s in ipairs(n.sd or {}) do if s:find("Cooldown Recovery Rate") and not s:find("Grenade") and not s:find("Warcry") then return true end end
  if n.dn=="Engineering Enigma" or n.dn=="Clever Construction" or n.dn=="Kite Runner" then return true end
  for _,s in ipairs(n.sd or {}) do if s:find("Hazard Area") then return true end end
  return false
end
local function U(o) local sc=(W*o.AverageDamage+(o.IgniteDPS or 0))/S0*100; local d=o.Life+o.EnergyShield; return sc-math.max(0,DEFMIN-d)/PEN, sc, d end
local function eval() build.buildFlag=true runCallback("OnFrame") local cf,base=build.calcsTab:GetMiscCalculator() return cf,base end
for it=1,80 do
  local cf,base=eval(); local u0,s0,d0=U(base)
  -- best removal (leaf-ish: dependents count 1)
  local bestR,bu=nil,-1e9
  for id,n in pairs(spec.allocNodes) do
    if not locked(n) and #n.depends==1 then
      local o=cf({removeNodes={[n]=true}}); local u=U(o); if u>bu then bu=u bestR=n end
    end
  end
  -- best add (frontier: unalloc linked to alloc)
  local bestA,ba=nil,-1e9
  for id,n in pairs(spec.nodes) do
    if not n.alloc and not n.ascendancyName and n.type~="Mastery" and n.type~="ClassStart" and n.path and #n.path==1 then
      local o=cf({addNodes={[n]=true}}); local u=U(o); if u>ba then ba=u bestA=n end
    end
  end
  -- try swap: remove bestR then add best
  if not bestR or not bestA then break end
  spec:DeallocNode(bestR) spec:AddUndoState() local cf2,b2=eval()
  local bestA2,ba2=nil,-1e9
  for id,n in pairs(spec.nodes) do
    if not n.alloc and n~=bestR and not n.ascendancyName and n.type~="Mastery" and n.type~="ClassStart" and n.path and #n.path==1 then
      local o=cf2({addNodes={[n]=true}}); local u=U(o); if u>ba2 then ba2=u bestA2=n end
    end
  end
  if bestA2 and ba2>u0+0.05 then
    spec:AllocNode(bestA2) local _,b3=eval(); local u3,s3,d3=U(b3)
    print(string.format("it%d -%s +%s U=%.2f score=%.1f%% def=%d", it, bestR.dn, bestA2.dn, u3, s3, d3))
  else
    spec:AllocNode(bestR) print("stop", it) break
  end
end
local _,b=eval(); local u,s,d=U(b); local o=b
print(string.format("FINAL score=%.1f%% def=%d hit=%.0f ign=%.0f life=%d es=%d int=%d", s, d, o.AverageDamage, o.IgniteDPS, o.Life, o.EnergyShield, o.Int))
local t={} for id,n in pairs(spec.allocNodes) do if not n.ascendancyName and n.type~="ClassStart" then t[#t+1]=id end end table.sort(t)
local f=io.open(os.getenv("OUT") or "/home/claude/screen/ls_out.json","w") f:write(json.encode(t)) f:close()
