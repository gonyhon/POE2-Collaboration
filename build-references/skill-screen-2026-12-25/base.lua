local SRC="/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src"
package.path = SRC.."/../runtime/lua/?.lua;"..SRC.."/../runtime/lua/?/init.lua;" .. package.path
package.cpath = "/home/claude/luautf8/?.so;" .. package.cpath
local _dofile=dofile; local shim=false
dofile=function(f) local r=_dofile(f) if f=="_SimpleGraphic.def.lua" and not shim then _dofile("/home/claude/pobh/zlib_shim.lua") shim=true end return r end
dofile("HeadlessWrapper.lua")
dofile=_dofile
if not shim then _dofile("/home/claude/pobh/zlib_shim.lua") end
