dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local DEFMIN=4500 local PEN=30
local START=os.getenv("START") or "/home/claude/screen/ls5_out.json"
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open(START):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s") build.configTab.input.conditionEnemyFireExposure=true
if os.getenv("NOMOT") then build.configTab.input.conditionCritRecently=true end
build.configTab:BuildModList()
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1")
local GFT=#build.skillsTab.socketGroupList-1 local GCO=#build.skillsTab.socketGroupList
build.configTab.input.conditionEnemyIgnited=true build.configTab:BuildModList()
local spec=build.spec
local LAM=tonumber(os.getenv("LAM") or 1)
local C0
local function ev()
  build.mainSocketGroup=GCO build.buildFlag=true runCallback("OnFrame") local c2,b2=build.calcsTab:GetMiscCalculator()
  build.mainSocketGroup=GFT build.buildFlag=true runCallback("OnFrame") local c1,b1=build.calcsTab:GetMiscCalculator()
  b1.CONC=b2.AverageDamage
  local function cf(arg) local o=c1(arg) local o2=c2(arg) o.CONC=o2.AverageDamage return o end
  return cf,b1
end
local _,B0=ev() local S0=(B0.IgniteDPS+0.3*B0.AverageDamage) C0=B0.CONC
local function U(o) local s=(((o.IgniteDPS or 0)+0.3*(o.AverageDamage or 0))/S0*100 + LAM*(o.CONC/C0*100))/(1+LAM) local d=o.Life+o.EnergyShield return s-math.max(0,DEFMIN-d)/PEN, s, d end
local function locked(n)
  if n.type=="ClassStart" or n.ascendancyName or n.type=="Mastery" or n.isJewelSocket or n.type=="Socket" then return true end
  for _,s in ipairs(n.sd or {}) do if (s:find("Cooldown Recovery Rate") and not s:find("Grenade")) or s:find("Hazard Area") then return true end end
  return n.dn=="Engineering Enigma" or n.dn=="Clever Construction" or n.dn=="Kite Runner"
end
local cf,b=ev() local best,bu=nil,-1e9
for id,n in pairs(spec.allocNodes) do
  if not locked(n) and #(n.depends or {})<=1 then local o=cf({removeNodes={[n]=true}}) local u=U(o) if u>bu then bu=u best=n end end
end
print("drop",best.dn,best.id,bu) spec:DeallocNode(best)
local _,o=ev() local u,s,d=U(o)
local n=0 for _ in pairs(spec.allocNodes) do n=n+1 end
print(string.format("CONC=%.0f (%.1f%%%%)",o.CONC,100*(o.CONC/C0-1))) print(string.format("FINAL score=%.1f%% def=%d hit=%.0f ign=%.0f life=%d es=%d str=%d dex=%d int=%d nodes=%d", s,d,o.AverageDamage,o.IgniteDPS,o.Life,o.EnergyShield,o.Str,o.Dex,o.Int,n))
local t={} for id,nn in pairs(spec.allocNodes) do if not nn.ascendancyName and nn.type~="ClassStart" then t[#t+1]=id end end table.sort(t)
io.open(os.getenv("OUT") or "/home/claude/screen/ls6_out.json","w"):write(json.encode(t))
