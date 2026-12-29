#!/bin/bash
# 사용: run.sh <spec.json> <startNode> <tag>
set -e
D=/home/claude/poe2-collaboration/build-references/neutral-eval-20261229
SRC=/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src
SPEC=$1; START=$2; TAG=$3; DEF=${DEF:-3500}
cd $SRC
mk(){ python3 -c "import json,sys;d=json.load(open('$SPEC'));d.update(json.loads(sys.argv[1]));json.dump(d,open('/tmp/$TAG.spec.json','w'))" "$1"; }
LJ=/home/claude/luajit/src/luajit
mk '{"mode":"marg","tree":null,"out":"/tmp/'$TAG'.m0.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $D/neval.lua 2>/dev/null | grep marg
python3 $D/ilp_n.py /tmp/$TAG.m0.json - /tmp/$TAG.t1.json $START 113 $DEF 0 | head -2
for r in 1 2; do
 mk '{"mode":"marg","tree":"/tmp/'$TAG'.t'$r'.json","out":"/tmp/'$TAG'.m'$r'.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $D/neval.lua 2>/dev/null | grep marg
 python3 $D/ilp_n.py /tmp/$TAG.m$r.json /tmp/$TAG.t$r.json /tmp/$TAG.t$((r+1)).json $START 113 $DEF 0 | head -2
done
for r in 1 2 3; do mk '{"mode":"eval","tree":"/tmp/'$TAG'.t'$r'.json","out":"/tmp/'$TAG'.e'$r'.json"}'; echo -n "eval t$r "; SPEC=/tmp/$TAG.spec.json $LJ $D/neval.lua 2>/dev/null | tail -1; done
