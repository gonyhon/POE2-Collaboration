dofile("/home/claude/screen/base.lua")
local json=require("dkjson") 
newBuild()
build.characterLevelAutoMode=false build.characterLevel=90
local best={}
for id,b in pairs(data.itemBases) do
  if b.weapon and not b.hidden then
    local lv=(b.req and b.req.level) or 0
    if lv<=80 and (not best[b.type] or lv>best[b.type].lv) then best[b.type]={name=b.name,lv=lv} end
  end
end
local function wfor(gem)
  if gem.tags and gem.tags.trap then return best["Trap"].name,"Trap" end
  local r=gem.weaponRequirements
  if not r then return nil end
  local first=r:match("^([^,&]+)"):gsub("%s+$","")
  local map={["Any Martial Weapon"]="Two Hand Mace",["Any Martial Weapon"]="Two Hand Mace",["Any Melee Martial Weapon or Unarmed"]="Two Hand Mace",["Any Melee Martial Weapon"]="Two Hand Mace",["Any non-Talisman Martial Weapon"]="Two Hand Mace",["Any non-Talisman Melee Martial Weapon"]="Two Hand Mace",["Dual Swords"]="One Hand Sword",["Dagger "]="Dagger"}
  local ty=map[first] or first
  if best[ty] then return best[ty].name,ty end
  return nil,first
end
local out={}
local n=0
for gemId,gem in pairs(data.gems) do
  local ge=gem.grantedEffect
  if ge and not ge.support and not ge.hidden and gem.tags and not gem.tags.support then
    local wname,wt=wfor(gem)
    newBuild()
    build.characterLevelAutoMode=false build.characterLevel=90
    build.configTab.input.enemyIsBoss="Pinnacle"
    local wok=false if wname then build.itemsTab:CreateDisplayItemFromRaw("New Item\n"..wname.."\n") if build.itemsTab.displayItem then build.itemsTab:AddDisplayItem() wok=true end end
    local ok,err=pcall(function()
      build.skillsTab:PasteSocketGroup(gem.name.." 20/0  1") build.mainSocketGroup=1
      build.buildFlag=true runCallback("OnFrame")
    end)
    local o=build.calcsTab.mainOutput or {}
    local cd,uses=nil,nil
    for _,k in ipairs({"grantedEffectId","additionalGrantedEffectId1","additionalGrantedEffectId2","additionalGrantedEffectId3"}) do
      local id=gem[k]; local g=id and data.skills[id]
      if g and g.levels and g.levels[20] and g.levels[20].cooldown then cd=math.max(cd or 0,g.levels[20].cooldown) uses=g.levels[20].storedUses end
    end
    local ms=build.calcsTab.mainEnv and build.calcsTab.mainEnv.player.mainSkill
    out[#out+1]={gem=gem.name,id=gemId,weapon=wname,wok=wok,wt=wt,ok=ok,err=ok and nil or tostring(err),
      avg=o.AverageDamage or o.AverageHit, speed=o.Speed, cd=cd,uses20=uses,hitc=o.AccuracyHitChance, uses=o.StoredUses, dps=o.TotalDPS, dot=o.TotalDot,
      ign=o.IgniteDPS, bleed=o.BleedDPS, pois=o.TotalPoisonDPS or o.PoisonDPS, comb=o.CombinedDPS, fullDps=o.FullDPS,
      skill=ms and ms.activeEffect.grantedEffect.name, part=ms and ms.skillPartName, types=gem.tags and table.concat((function() local t={} for k,v in pairs(gem.tags) do if v then t[#t+1]=k end end return t end)(),",")}
    n=n+1
  end
end
local f=io.open("/home/claude/screen/screen.json","w") f:write(json.encode(out)) f:close()
print("done",n)
