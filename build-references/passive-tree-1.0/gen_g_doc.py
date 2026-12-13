# 6차안 G 레벨업 순서 문서 생성
import json,sys; sys.path.insert(0,'.')
from plan import *
O=json.load(open('order-lv90-g.json')); pts=O['order']; am=O['attr']
rows=json.load(open('rows-lv90-g.json'))
F=json.load(open('order-lv90-f.json'))['order']; G=set(pts)
AL={'S':'힘','D':'민','I':'지'}
def seg(a,b):
    out=[]
    for k in pts[a-1:b]:
        nm=('속성('+AL[am[k]]+')') if k in am else name(k)
        if out and out[-1][0]==nm: out[-1][1]+=1
        else: out.append([nm,1])
    return ' → '.join(f'{n}×{c}' if c>1 else n for n,c in out)
L=["# 쉐도우 덫 빌드 · 패시브 트리 6차안 G (혼합안 보수, 2026-12-13)\n",
"결정(대곤님, 2026-12-13): 전수 재점검(../shadow-trap-tree-fullscope-recheck-2026-12-13.md) 결과 중 **보수안**(실행 7: 빙결 3종 유지)을 채택.\n",
"## 트리 F와 달라진 점",
"- 추가: 자연의 이빨(Nature's Bite), 살상 본능(Killer Instinct), 메아리 화염(Echoing Flames), Weak Points(경로상 노드)",
"- 제거: Paralysed in Fear, Concussive Attack, Catalytic Trigger(기폭 발동), Efficient Contraptions(효율적인 장치), Coming Calamity(다가오는 대재난)",
"- 유지: 기후 변화·결빙·Shattering(빙결 3종), Escalating Mayhem, Clever Construction",
"- 가치(판단 모델, 재사용 계수 2배 기준): 161.9 → 195.6. 생존 합 31.3 그대로. 속성 노드 34 → 33(힘 17 / 민첩 8 / 지능 8).",
"- Weak Points는 시작 근처 경로에 있어 7점째에 찍힌다. 피해 상태이상(점화) 조건이라 화염층(52레벨) 전에는 피해 16% 부분이 꺼져 있다.\n",
"## 순서 변경 (2026-12-13, 대곤님 지적)",
"- 처음 순서는 Shattering 다음에 자연의 이빨(속성 12개를 지나 15점)을 찍었다. 저레벨에 너무 멀다는 지적으로 바꿨다.",
"- 지금 순서: Shattering → 철저한 계획(2점) → 살상 본능(6점) → 메아리 서리(6점) → 공학의 수수께끼 → 공병 특기 → 무형 → 얇은 얼음 → 우주 노출 → 결빙 → 자연의 이빨.",
"- 2차 변경(같은 날, 보스 딜 부족): 무형 다음 속성 노드 길이 냉기 노드와 겹쳐서, 얇은 얼음(언 적에게 명중 피해 50%, 50점)·우주 노출(냉기 관통 18%, 55점)·결빙(63점)을 자연의 이빨(66점)보다 먼저 찍는다. 67점 이후는 같다.",
"- 메아리 서리(최근 냉각 시 원소 피해 30% 증가)는 원래 G에 있던 노드다. 동결의 덫이 냉각을 걸어서 초반부터 켜진다. 94점에서 29점으로 앞당겼다.",
"- 완성 트리(113점)는 같다. 순서만 바뀌었다. 속성 노드의 힘·민·지 배분은 같은 누적 패턴(힘 우선)으로 다시 붙였다.\n",
"## 지금 캐릭터에서 할 일 (리스펙)",
"트리 F 순서대로 찍어 왔다면, 지금까지 찍은 번호 안에 있는 아래 노드를 환급하고 G 순서로 다시 찍는다. 저레벨이라 금화 비용이 작다.\n",
"| F 순서 번호 | 환급할 노드 |","|---|---|"]
for i,k in enumerate(F[:35]):
    if k not in G: L.append(f"| {i+1} | {name(k)} |")
L.append("\n- 환급 뒤 아래 순서표의 1번부터 대조해 빠진 노드를 채운다.\n")
L.append("## 요약표 (레벨은 vaal.tools 0.x 기준 추정)")
L.append("| 단계 | 포인트 | 레벨(추정) | 노터블 | 한글 | 경로 |\n|---|---|---|---|---|---|")
for st,a,b,la,lb,tn,ko,path,_ in rows:
    isn=bool(resolve(tn)) and bool(N[resolve(tn)[0]].get('isNotable'))
    L.append(f"| {st} | {a}–{b} | {la}–{lb} | {'**'+tn+'**' if isn else tn} | {ko if isn else ''} | {seg(a,b)} |")
L+=["\n## 파일",
"- vaal.tools 링크: vaal-link-lv90-g.txt (5단계 30·69·96·107·113점, 2026-12-13 가져오기 확인: 113/125, 전직 8/8)",
"- PoB 코드: shadow_trap_lv90_g.pobcode / XML: shadow_trap_lv90_g.xml",
"- 노드 목록: final-lv90-ilp-h-R6-lockcdr2.json, 순서: order-lv90-g.json, 생성: gen_g.py, vaal_g.py, gen_g_doc.py",
"\n## 미확인",
"- 레벨 추정은 0.x 캠페인 기준이다(1.0과 다를 수 있음).",
"- 살상 본능의 생명력 가득 유지율(CQ74). 메아리 화염·Weak Points는 점화가 실제로 걸려야 켜진다(화염 덫, 52레벨 이후)."]
open('shadow-trap-levelup-order-g.md','w',encoding='utf-8').write('\n'.join(L)+'\n')
for st,a,b,la,lb,tn,ko,path,_ in rows: print(a,b,la,lb,ko or tn,'|',seg(a,b))
