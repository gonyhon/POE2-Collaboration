local n=0; local mk=function() return setmetatable({},{__index=function(t,k) n=n+1; rawset(t,k,2^(n%30)); return t[k] end}) end; SkillType=mk(); KeywordFlag=mk(); ModFlag=mk(); DamageType=mk()
local mod=function(...) return {...} end
local flag=function(...) return {...} end
local skill=function(...) return {...} end
local S={}
for _,f in ipairs({"Data/Skills/act_int.lua","Data/Skills/other.lua"}) do
  local fn=assert(loadfile(f))(); fn(S, mod, flag, skill)
end
local want={ConcussiveTrapPlayer=1,ThrowConcussiveTrapPlayer=1,FreezingTrapPlayer=1,ThrowFreezingTrapPlayer=1,ShrapnelTrapPlayer=1,DartTrapsPlayer=1}
for id,s in pairs(S) do
  if (s.name=="Concussive Trap" or s.name=="Freezing Trap" or s.name=="Shrapnel Trap" or s.name=="Dart Traps") then
    for si,ss in ipairs(s.statSets or {}) do
      local stats=ss.stats or {}
      local lv=ss.levels or {}
      -- find stats that change at discrete points (integer counts)
      for k,name in ipairs(stats) do
        local seq={}
        for L=1,40 do local r=lv[L]; if r then seq[#seq+1]=tostring(r[k]) end end
        local uniq={} local cnt=0 for _,v in ipairs(seq) do if not uniq[v] then uniq[v]=true cnt=cnt+1 end end
        if cnt>1 and cnt<8 then
          local ch={} local prev=nil
          for L=1,40 do local r=lv[L]; if r then local v=r[k]; if v~=prev then ch[#ch+1]=L..":"..tostring(v); prev=v end end end
          print(id, si, ss.label, name, table.concat(ch," "))
        end
      end
    end
  end
end
