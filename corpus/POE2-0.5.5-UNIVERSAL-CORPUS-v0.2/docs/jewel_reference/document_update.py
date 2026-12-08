import json, hashlib
from pathlib import Path
ROOT=Path.cwd()
def load(p):return json.loads(Path(p).read_text(encoding='utf8'))
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
review=ROOT.parent/'independent_reviews/base_items_20260919_b1043388'
manifest=load(review/'evidence_manifest.json')
checks=[]
for name,r in manifest.items():
 b=(review/name).read_bytes();checks.append({'path':str(review/name),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'matches':len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']})
assert all(x['matches'] for x in checks)
write('docs/base_items/independent_review_read.json',{'review':str(review/'REVIEW.md'),'result':load(review/'final_results.json'),'manifest_checks':checks,'notice':'기존 독립 증거 직접 열람·manifest 대조. 검증기 재실행·증거 재복제 없음.'})
closure='''## 2026-09-19 독립 검토 반영 — 포함36분류 마감

**포함36분류의 기초 자료 확보·통합 조회 독립 검토 완료·이번 단계 마감. AUDITED_PARTIAL 유지.**

직접 읽은 독립 REVIEW·final_results·evidence_manifest의 출처는 ../independent_reviews/base_items_20260919_b1043388이다. 독립 보고는 필수 결함 없음, 원문4191표·40416행·82152셀 대조 및 CLI30회(정상29회 exit0, 없는 snapshot1회 의도된 exit1)를 기록한다. 아래 과거 자체 검증과 별도 출처다. 이번에는 검증기를 재실행하지 않았고 증거 manifest의 파일별 바이트·SHA-256만 대조했다. [열람·대조 기록](LINKREAD) · [독립 보고](LINKREVIEW).

독립 검사 최초81건은 검사기 상대 경로 해석 문제였고 후속 검사에서 해소됐다. 생산 결함으로 바꾸지 않는다. scope_pending14계통, 관련34블록 미해석, 표현별 Metadata 귀속·계산 조건·버전·게임 적용 한계는 그대로다. 없는 snapshot의 간결한 오류 안내와 Markdown 링크·좌표 안내는 선택적 개선이며 이번에 구현하지 않았다.

'''
for target in ['STATUS.md','human_corpus/SOURCE_INDEX.md','docs/base_items/REPORT.md','docs/base_items/README.md']:
 p=Path(target);text=p.read_text(encoding='utf8')
 prefix='../' if target=='STATUS.md' else ('../../' if target.startswith('human') else '../../../')
 local='docs/base_items/' if target=='STATUS.md' else ('../docs/base_items/' if target.startswith('human') else '')
 block=closure.replace('LINKREAD',local+'independent_review_read.json').replace('LINKREVIEW',prefix+'independent_reviews/base_items_20260919_b1043388/REVIEW.md')
 first,rest=text.split('\n',1)
 write(p,first+'\n\n'+block+'## 이전 기록 (당시 상태)\n'+rest)
r=load('raw/repoe/base_items.min.json')
registry=load('derived/base_items/20260919/index.json')['registry']
mapping={'Stackable_Currency':['StackableCurrency'],'Omen':['Omen'],'Incubators':['Incubator','IncubatorStackable'],'Map_Fragments':['MapFragment'],'Misc_Map_Items':['MiscMapItem'],'Inscribed_Ultimatum':['UltimatumKey'],'Trial_Coins':['ItemisedSanctum'],'Pinnacle_Keys':['PinnacleKeyStackable','PinnacleKey_OLD'],'Vault_Keys':['VaultKey']}
scope=[]
for item in registry:
 if item['scope']!='scope_pending':continue
 c=item['category'];classes=mapping.get(c,[])
 matches=[{'metadata':k,'name':v.get('name'),'item_class':v.get('item_class'),'pointer':'/'+k.replace('~','~0').replace('/','~1')} for k,v in r.items() if v.get('item_class') in classes or (c=='/kr/Catalysts' and 'catalyst' in v.get('tags',[])) or (c=='/kr/Splinter' and any('splinter' in t.lower() for t in v.get('tags',[])))]
 scope.append({'category':c,'name':item['name'],'source_url':item['url'],'source_evidence':item['scope_evidence'],'status':'저장 자료 읽기층 필요' if matches else '범위 결정 필요','repoe_candidates':matches,'candidate_rule':classes or ('tag 문자열 후보' if c in ('/kr/Catalysts','/kr/Splinter') else '대응 class 확인 불가'),'limits':'페이지와 class의 동일 범위 미확정. 후보 수는 게임 총수·전수 확보율이 아님. 한국어 상세 전체는 미확보/미확인.'})
write('docs/base_items/scope_followup.json',scope)
rows=['# scope_pending14 후속 범위 대조','AUDITED_PARTIAL. 새 수집 없음. RePoE base_items의 실제 item_class/tag 후보를 대조했으며 PoE2DB 페이지와 확정 연결하지 않았다.','|계통|분류|저장 후보 Metadata 수|근거|\n|---|---|---:|---|']
for x in scope:rows.append(f"|{x['name']} ({x['category']})|{x['status']}|{len(x['repoe_candidates']) if x['repoe_candidates'] else '미확인'}|{x['candidate_rule']}|")
rows+=['','기존 조회로 계통 전체 충족을 확인한 항목은 없다. Omen은 기존 Base Items Ref4페이지만 부분 조회 가능하다. baseline bases의 itemClass는 장비·주얼27종이며 이14계통은 없다. Modifiers의 base 관계 조회는 연결된 mod 탐색이며 이 계통 아이템 상세 읽기층과 다르다. RePoE는 과거·미사용 가능 항목도 포함하므로 후보를 게임 유효 목록으로 삼지 않는다.',
'한국어 이름·용도·효과 상세까지 목적에 포함하면 저장 후보 계통도 신규 확보가 필요하다. 전체 외부 목록을 확인하지 않았으므로 신규 URL 수·누락 총수는 산출하지 않았다. 은신처·장식물·금고는 아이템과 월드 오브젝트의 목적 경계를 먼저 결정한다. 이 세 계통의 대응 원문 유무는 이번 확인에서 미확인이다.',
'[출처 URL·원문 위치·실제 Metadata 후보](scope_followup.json). 범위14는 해소 또는 제외 처리하지 않았다. baseline 무기스킬394키 읽기층은 대기이며 이번 실행 대상이 아니다.']
write('docs/base_items/SCOPE_FOLLOWUP.md','\n'.join(rows))
print('독립 증거 manifest 일치',len(checks),'파일; 범위',len(scope))
