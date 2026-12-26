dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local DEFMIN=4500 local PEN=30
local START=os.getenv("START") or "/home/claude/screen/ls5_out.json"
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open(START):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s") build.configTab.input.enemyFireResist=30 build.configTab.input.enemyIsBoss="Pinnacle"
if os.getenv("NOMOT") then build.configTab.input.conditionCritRecently=true end
build.configTab:BuildModList()

local function rep(slot,base,fix)
  local it=build.itemsTab.items[build.itemsTab.slots[slot].selItemId]
  local raw=it.raw:gsub("\n[^\n]*\n(Quality)", "\n"..base.."\n%1",1)
  if fix then raw=raw:gsub("increased Energy Shield","increased Evasion and Energy Shield") end
  build.itemsTab:CreateDisplayItemFromRaw(raw) local ni=build.itemsTab.displayItem build.itemsTab:AddDisplayItem()
  build.itemsTab.slots[slot]:SetSelItemId(ni.id)
end
if os.getenv("HYB") then rep("Helmet","Brigand Mask",true) rep("Body Armour","Sleek Jacket",false) rep("Boots","Wanderer Shoes",false) build.itemsTab:PopulateSlots() end
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Elemental Weakness 18/0  1\nHeightened Curse 20/0  1\nProlonged Duration II 20/0  1\nRapid Casting II 20/0  1\nMagnified Area II 20/0  1")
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
local _,B0=ev() local S0=(B0.IgniteDPS+0.3*B0.AverageDamage) C0=B0.CONC local E0=B0.TotalEHP local WD=tonumber(os.getenv("WD") or 0) print(string.format("START ign=%.0f EHP=%.0f eva=%d es=%d evade=%s",B0.IgniteDPS,B0.TotalEHP,B0.Evasion,B0.EnergyShield,tostring(B0.EvadeChance)))
local function U(o) local s=(((o.IgniteDPS or 0)+0.3*(o.AverageDamage or 0))/S0*100 + LAM*(o.CONC/C0*100))/(1+LAM) local d=o.Life+o.EnergyShield return s-math.max(0,DEFMIN-d)/PEN + WD*((o.TotalEHP or E0)/E0*100-100), s, d end
local function locked(n)
  if n.type=="ClassStart" or n.ascendancyName or n.type=="Mastery" or n.isJewelSocket or n.type=="Socket" then return true end
  for _,s in ipairs(n.sd or {}) do if (s:find("Cooldown Recovery Rate") and not s:find("Grenade")) or s:find("Hazard Area") then return true end end
  return n.dn=="Engineering Enigma" or n.dn=="Clever Construction" or n.dn=="Kite Runner"
end
local function cnt() local c=0 for _ in pairs(spec.allocNodes) do c=c+1 end return c end
local N0=cnt() local BAN={}
for iter=1,25 do
  local cf,b=ev() local u0=U(b)
  local rems={}
  for id,n in pairs(spec.allocNodes) do
    if not locked(n) then
      local r={[n]=true} local ok=true local k=1
      for _,d in ipairs(n.depends or {}) do if d~=n then if locked(d) then ok=false end r[d]=true k=k+1 end end
      if ok and k<=4 then local o=cf({removeNodes=r}) rems[#rems+1]={n=n,r=r,k=k,u=U(o)} end
    end
  end
  table.sort(rems,function(a,c) return a.u>c.u end)
  local adds={}
  for id,n in pairs(spec.nodes) do
    if not n.alloc and n.path and #n.path>0 and #n.path<=4 and not locked(n) then
      local a={} for _,p in ipairs(n.path) do a[p]=true end local o=cf({addNodes=a})
      adds[#adds+1]={n=n,k=#n.path,g=(U(o)-u0)}
    end
  end
  table.sort(adds,function(a,c) return a.g/a.k>c.g/c.k end)
  local best=nil local bu=u0+0.05
  for i=1,math.min(15,#rems) do local R=rems[i]
    for j=1,math.min(25,#adds) do local A=adds[j]
      if A.k<=R.k and not R.r[A.n] and not BAN[R.n.id..":"..A.n.id] then
        local inpath=false for _,p in ipairs(A.n.path) do if R.r[p] then inpath=true end end
        if not inpath then
          local a={} for _,p in ipairs(A.n.path) do a[p]=true end
          local o=cf({removeNodes=R.r, addNodes=a}) local u=U(o)
          if u>bu then bu=u best={R=R,A=A} end
        end
      end
    end
  end
  if not best then print("stop",iter) break end
  for nd in pairs(best.R.r) do if nd.alloc then spec:DeallocNode(nd) end end
  ev() spec:AllocNode(best.A.n)
  local _,bt=ev() if cnt()>N0 or U(bt)<=u0 then
    spec:DeallocNode(best.A.n) for nd in pairs(best.R.r) do spec:AllocNode(nd) end ev()
    BAN[best.R.n.id..":"..best.A.n.id]=true print("revert",best.R.n.dn,best.A.n.dn,cnt()) goto cont end
  local _,bb=ev() local u,s,d=U(bb)
  print(string.format("it%d -%s(%d) +%s(%d) U=%.2f score=%.1f%% def=%d n=%d", iter, best.R.n.dn, best.R.k, best.A.n.dn, best.A.k, u, s, d, cnt()))
  ::cont::
end
local _,o=ev() local u,s,d=U(o)
local n=0 for _ in pairs(spec.allocNodes) do n=n+1 end
print(string.format("CONC=%.0f (%.1f%%%%)",o.CONC,100*(o.CONC/C0-1))) print(string.format("FINALDEF EHP=%.0f (%+.1f%%) eva=%d es=%d life=%d evade=%s ign=%.0f", o.TotalEHP, 100*(o.TotalEHP/E0-1), o.Evasion, o.EnergyShield, o.Life, tostring(o.EvadeChance), o.IgniteDPS)) print(string.format("FINAL score=%.1f%% def=%d hit=%.0f ign=%.0f life=%d es=%d str=%d dex=%d int=%d nodes=%d", s,d,o.AverageDamage,o.IgniteDPS,o.Life,o.EnergyShield,o.Str,o.Dex,o.Int,n))
local t={} for id,nn in pairs(spec.allocNodes) do if not nn.ascendancyName and nn.type~="ClassStart" then t[#t+1]=id end end table.sort(t)
io.open(os.getenv("OUT") or "/home/claude/screen/ls6_out.json","w"):write(json.encode(t))
