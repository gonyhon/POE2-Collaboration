# 6차안 G 레벨업 순서 문서 생성
import json,sys; sys.path.insert(0,'.')
from plan import *
O=json.load(open('order-lv90-g2.json')); pts=O['order']; am=O['attr']
rows=json.load(open('rows-lv90-g2.json'))
F=json.load(open('order-lv90-g.json'))['order']; G=set(pts)
AL={'S':'힘','D':'민','I':'지'}
def seg(a,b):
    out=[]
    for k in pts[a-1:b]:
        nm=('속성('+AL[am[k]]+')') if k in am else name(k)
        if out and out[-1][0]==nm: out[-1][1]+=1
        else: out.append([nm,1])
    return ' → '.join(f'{n}×{c}' if c>1 else n for n,c in out)
L=["# 쉐도우 덫 빌드 · 패시브 트리 G2 (냉기 엔진, 2026-12-15)\n",
"근거: 엮는 자의 덫 제외(F238) 후 재점검(../shadow-trap-tree-fullscope-recheck-2026-12-13.md 10절). 대곤님 요청으로 G2 파일 생성(2026-12-15).\n",
"## 트리 G와 달라진 점",
"- 1~94점은 G와 같다(기후 변화까지).",
"- 95점부터: 메아리 화염(Echoing Flames)·원소 피해 소형·위해 요소 피해 소형 1개 → 다가오는 대재난(Coming Calamity, 얼음의 전령 영향 중 냉기 피해 40% 증가)·전령 피해 소형 2개. 속성 노드 위치 1개 조정.",
"- 이유: 화염층이 없어 점화 조건 노드(메아리 화염)가 거의 꺼진다. 가치표(NOFIRE) 200.6 → 203.4.",
"- 전제: 얼음의 전령 상시 유지.\n"]
L.append("## 요약표 (레벨은 vaal.tools 0.x 기준 추정)")
L.append("| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |\n|---|---|---|---|---|---|")
for st,a,b,la,lb,tn,ko,path,_ in rows:
    isn=bool(resolve(tn)) and bool(N[resolve(tn)[0]].get('isNotable'))
    L.append(f"| {st} | {a}–{b} | {la}–{lb} | {'**'+tn+'**' if isn else tn} | {ko if isn else ''} | {seg(a,b)} |")
L+=["\n## 파일",
"- vaal.tools 링크: vaal-link-lv90-g2.txt (5단계 30·69·96·107·113점, G와 같은 인코더. vaal.tools 가져오기 확인 전)",
"- PoB 코드: shadow_trap_lv90_g2.pobcode / XML: shadow_trap_lv90_g2.xml",
"- 노드 목록: final-lv90-ilp-h-R6-nofire-keepg66.json, 순서: order-lv90-g2.json, 생성: gen_g2.py, vaal_g2.py, gen_g2_doc.py",
"\n## 미확인",
"- 레벨 추정은 0.x 캠페인 기준이다(1.0과 다를 수 있음).",
"- 살상 본능의 생명력 가득 유지율(CQ74). Weak Points의 '피해 상태 이상'은 화살침 덫 중독으로 켜지는 것으로 본다(추정). 기후 변화 유지는 판단(10절 민감도: 사실상 동률)."]
open('shadow-trap-levelup-order-g2.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
for st,a,b,la,lb,tn,ko,path,_ in rows: print(a,b,la,lb,ko or tn,'|',seg(a,b))
