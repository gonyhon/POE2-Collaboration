#!/bin/bash
# 사용: run2.sh <spec.json(절대경로)> <startNode> <tag>  — 빈 트리 한계가치 → 탐욕 → 국소 ILP → 재한계가치 → 국소 ILP → 평가
D=/home/claude/poe2-collaboration/build-references/neutral-eval-20261229
E=/home/claude/poe2-collaboration/build-references/minion-corpse-20261230
SRC=/home/claude/pathofbuildingcommunity/pathofbuilding-poe2/src
SPEC=$1; START=$2; TAG=$3; DEF=${DEF:-2200}; LJ=/home/claude/luajit/src/luajit
cd $SRC
mk(){ python3 -c "import json,sys;d=json.load(open('$SPEC'));d.update(json.loads(sys.argv[1]));json.dump(d,open('/tmp/$TAG.spec.json','w'))" "$1"; }
ev(){ mk '{"mode":"eval","tree":"'$1'","out":"/tmp/'$TAG'.'$2'.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $E/mcval.lua 2>/dev/null | tail -1; }
[ -s /tmp/$TAG.m0.json ] || { mk '{"mode":"marg","tree":null,"out":"/tmp/'$TAG'.m0.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $E/mcval.lua 2>/dev/null | grep marg; }
python3 $D/greedy.py /tmp/$TAG.m0.json /tmp/$TAG.g.json $START 113 $DEF
echo "eval g: $(ev /tmp/$TAG.g.json eg)"
RADIUS=5 timeout 600 python3 $D/ilp_n.py /tmp/$TAG.m0.json /tmp/$TAG.g.json /tmp/$TAG.t1.json $START 113 $DEF 30 | head -1
echo "eval t1: $(ev /tmp/$TAG.t1.json e1)"
mk '{"mode":"marg","tree":"/tmp/'$TAG'.t1.json","out":"/tmp/'$TAG'.m1.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $E/mcval.lua 2>/dev/null | grep marg
RADIUS=5 timeout 600 python3 $D/ilp_n.py /tmp/$TAG.m1.json /tmp/$TAG.t1.json /tmp/$TAG.t2.json $START 113 $DEF 30 | head -1
echo "eval t2: $(ev /tmp/$TAG.t2.json e2)"
mk '{"mode":"marg","tree":"/tmp/'$TAG'.t2.json","out":"/tmp/'$TAG'.m2.json"}'; SPEC=/tmp/$TAG.spec.json $LJ $E/mcval.lua 2>/dev/null | grep marg
RADIUS=5 timeout 600 python3 $D/ilp_n.py /tmp/$TAG.m2.json /tmp/$TAG.t2.json /tmp/$TAG.t3.json $START 113 $DEF 30 | head -1
echo "eval t3: $(ev /tmp/$TAG.t3.json e3)"
echo DONE
