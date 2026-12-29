-- v10 국소 탐색: v9에서 출발, 설정 교정(2026-12-29)
-- 교정: 냉기 그룹 끔, 화염의 전령 그룹 추가, 장비 최종 계획(보석 대리), 점화 3중첩(F439), 보스 아비터(82, 화염 -45),
--       맵핑(일반, 80, 화염 0) 화염 덫 타격 + 뇌진탕 타격, 가중 보스 65 : 맵핑 35, 최근 치명타 있음(보수), 생명력+보호막 4500 하한
dofile("/home/claude/screen/base.lua")
local json=require("dkjson")
local DEFMIN=4500 local PEN=30 local WB=tonumber(os.getenv("WB") or 0.65)
local START=os.getenv("START") or "/home/claude/poe2-collaboration/build-references/passive-tree-1.0/final-fire-trap-oil-v9-lv90.json"
local x=io.open("/home/claude/screen/B_fire_tree.xml"):read("*a"); local sel=json.decode(io.open(START):read("*a")); local t={} for _,v in ipairs(sel) do t[#t+1]=tostring(v) end for _,v in ipairs({1894,27091,36668,38263,45406,56451,58418}) do t[#t+1]=tostring(v) end
x=x:gsub('(<Spec [^>]-nodes=")[^"]*"', function(a) return a..table.concat(t,",")..'"' end)
loadBuildFromXML(x,"s")
for _,g in ipairs(build.skillsTab.socketGroupList) do g.enabled=false end
build.skillsTab:PasteSocketGroup("Herald of Ash 15/0  1\nMagnified Area II 20/0  1\nWildfire 20/0  1\nFiery Death 20/0  1\nDeadly Herald 20/0  1")
build.skillsTab:PasteSocketGroup("Fire Trap 19/20  1\nConcentrated Area 20/0  1\nElemental Armament II 20/0  1\nFire Attunement 20/0  1\nSearing Flame III 20/0  1\nSwift Affliction II 20/0  1")
build.skillsTab:PasteSocketGroup("Concussive Trap 19/20  1\nElemental Armament II 20/0  1\nFan the Flames II 20/0  1\nFire Attunement 20/0  1\nMulti Projectile II 20/0  1\nIncreased Area of Effect II 20/0  1")
local GFT=#build.skillsTab.socketGroupList-1 local GCO=#build.skillsTab.socketGroupList
local GEAR=os.getenv("GEAR")=="now" and "+1 to Strength" or "90% increased Critical Hit Chance\n+3 to Level of all Trap Skills\nAdds 27 to 41 Fire damage to Attacks\n18% reduced Physical Damage\n40% increased Ignite Magnitude\n30% increased Magnitude of Ailments you inflict\n20% increased Duration of Damaging Ailments on Enemies\n5% reduced Attack Speed"
local JS="Jewel 15438"
build.itemsTab:CreateDisplayItemFromRaw("Rarity: RARE\nTest\nRuby\n"..GEAR) local JIT=build.itemsTab.displayItem JIT:BuildModList()
local spec=build.spec
local function cfgBoss() local c=build.configTab.input c.enemyIsBoss="Pinnacle" c.enemyLevel=82 c.enemyFireResist=-45 c.conditionEnemyIgnited=true c.conditionCritRecently=true build.configTab:BuildModList() build.configTab.enemyModList:NewMod("Multiplier:IgniteStacks","BASE",3,"F439") end
local function cfgMap() local c=build.configTab.input c.enemyIsBoss="None" c.enemyLevel=80 c.enemyFireResist=0 c.conditionEnemyIgnited=true c.conditionCritRecently=true build.configTab:BuildModList() end
local function ev()
  cfgBoss() build.mainSocketGroup=GFT build.buildFlag=true runCallback("OnFrame") local calc=build.calcsTab:GetMiscCalculator()
  -- 주의: 계산기는 호출 시점의 설정·주 스킬을 읽는다(Calcs.lua initEnv). 호출마다 설정과 주 스킬을 맞춘다.
  local function cf(arg) arg=arg or {} arg.repSlotName=JS arg.repItem=JIT
    cfgBoss() build.mainSocketGroup=GFT local b=calc(arg)
    local B={BIGN=b.IgniteDPS or 0, BHIT=b.AverageDamage or 0, Life=b.Life, ES=b.EnergyShield, Str=b.Str, Dex=b.Dex, Int=b.Int, CRIT=b.CritChance}
    cfgMap() build.mainSocketGroup=GFT B.MFT=calc(arg).AverageDamage or 0
    build.mainSocketGroup=GCO B.MCO=calc(arg).AverageDamage or 0
    build.mainSocketGroup=GFT cfgBoss()
    return B
  end
  return cf, cf({})
end
local _,B0=ev()
local function boss(o) return o.BIGN+0.7*o.BHIT end
local S0b,S0f,S0c=boss(B0),B0.MFT,B0.MCO
local function U(o) local sb=boss(o)/S0b*100 local sm=(o.MFT/S0f*100+o.MCO/S0c*100)/2 local s=WB*sb+(1-WB)*sm local d=o.Life+o.ES return s-math.max(0,DEFMIN-d)/PEN, s, d, sb, sm end
print(string.format("START bossIgn=%.0f (%.0fs) bossHit=%.0f mapFT=%.0f mapConc=%.0f life+es=%d crit=%.1f", B0.BIGN, 18.9e6/B0.BIGN, B0.BHIT, B0.MFT, B0.MCO, B0.Life+B0.ES, B0.CRIT))
local function locked(n)
  if n.type=="ClassStart" or n.ascendancyName or n.type=="Mastery" or n.isJewelSocket or n.type=="Socket" then return true end
  for _,s in ipairs(n.sd or {}) do if (s:find("Cooldown Recovery Rate") and not s:find("Grenade")) or s:find("Hazard Area") then return true end end
  -- 사용자 방어 결정(v9 def1: 회피·보호막 노드) 및 생명력 노드 보존
  if n.alloc then for _,s in ipairs(n.sd or {}) do if s:find("Evasion") or s:find("Energy Shield") or s:find("maximum Life") then return true end end end
  return n.dn=="Engineering Enigma" or n.dn=="Clever Construction" or n.dn=="Kite Runner"
end

local cf,b=ev() local u0=U(b)
local adds={}
local MAXP=tonumber(os.getenv("MAXP") or 8)
for id,n in pairs(spec.nodes) do
  if not n.alloc and n.path and #n.path>0 and #n.path<=MAXP and not n.ascendancyName and n.type~="Mastery" and n.type~="ClassStart" and (n.isNotable or n.isKeystone or n.isJewelSocket or os.getenv("ALL")) then
    local a={} for _,p in ipairs(n.path) do a[p]=true end local o=cf({addNodes=a}) local u,s,d,sb,sm=U(o)
    adds[#adds+1]={n=n,k=#n.path,g=u-u0,sb=sb-100,sm=sm-100}
  end
end
table.sort(adds,function(a,c) return a.g/a.k>c.g/c.k end)
for j=1,math.min(tonumber(os.getenv("TOP") or 40),#adds) do local A=adds[j] print(string.format("%-34s %d점  U%+.2f (점당 %.2f)  보스%+.1f%% 맵%+.1f%%", A.n.dn, A.k, A.g, A.g/A.k, A.sb, A.sm)) end
