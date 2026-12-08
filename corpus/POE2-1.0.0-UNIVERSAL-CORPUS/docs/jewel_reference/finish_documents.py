import json
from pathlib import Path
root=Path.cwd()
d=json.loads((root/'derived/jewel_reference/index.json').read_text(encoding='utf8'))
lines=['# Jewels 하위 원문 분류별 색인','','baseline 0.5 · 구현·자체 검증 완료·독립 검토 대기. 항목 수는 게임 종류 수가 아니다.','','[사용법](README.md) · [JSON 원문 읽기층](../../derived/jewel_reference/index.json)','']
for category in ('cluster','timeless','crafted_mods'):
 lines+=['## '+category,'','|로컬 ID / 원문 pointer|원문 이름 또는 ID|','|---|---|']
 for row in d['records']:
  if row['category']!=category:continue
  v=row['raw_value'];name=v.get('name') or v.get('id') or '설명 객체 (이름 필드 없음)'
  lines.append('|'+row['record_id']+'|'+name.replace('|','\\|')+'|')
 lines+=['']
(root/'docs/jewel_reference/INDEX.md').write_text('\n'.join(lines),encoding='utf8')
for p,base in [('STATUS.md','docs/'),('human_corpus/SOURCE_INDEX.md','../docs/')]:
 path=root/p;t=path.read_text(encoding='utf8');head,rest=t.split('\n',1)
 block='\n\n## 2026-09-19 Jewels 잔여 읽기층\n\n**구현·자체 검증 완료·독립 검토 대기 · AUDITED_PARTIAL.** --jewel-baseline으로 baseline0.5 cluster3묶음(중첩55효과)·crafted_mods377행·timeless1설명 객체, 총381묶음의 원문을 조회한다. 기존 베이스9행·고유7행은 기존 경로를 재사용한다. ID381건·CLI20회 자체 확인, 보호1712파일 변경 없음. [보고]('+base+'jewel_reference/REPORT.md) · [사용법]('+base+'jewel_reference/README.md) · [14계통 후속 구분]('+base+'base_items/SCOPE_FOLLOWUP.md). 한국어 대응·현행 게임 포함·버전 인증은 미확정이며 무기스킬394키는 대기다.\n\n'
 path.write_text(head+block+rest,encoding='utf8')
p=root/'docs/jewel_reference/README.md';p.write_text(p.read_text(encoding='utf8').replace('名前 대신','검색어는'),encoding='utf8')
p=root/'human_corpus/JEWELS.md';t=p.read_text(encoding='utf8');p.write_text('# Jewels 자료 안내\n\n[하위 자료 읽기층·분류별 색인](../docs/jewel_reference/INDEX.md) · [사용법과 출처 구분](../docs/jewel_reference/README.md). 아래7행은 과거 wrapper 요약이며 실제 항목 수가 아니다.\n\n## 이전 wrapper 기록\n\n'+t,encoding='utf8')
raw=json.loads((root/'raw/gemling_table/jewels.json').read_text(encoding='utf8'))
mods=json.loads((root/'raw/repoe/mods.min.json').read_text(encoding='utf8'))
out={'notice':'실제 ID 문자열 겹침만 기록; 버전·효과 동일성 아님','crafted_id_matches':[{'jewel_pointer':'/crafted_mods/'+str(i),'id':v['id'],'repoe_pointer':'/'+v['id']} for i,v in enumerate(raw['crafted_mods']) if v['id'] in mods]}
(root/'docs/jewel_reference/evidence/inventory.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print('색인·최신 상태·출처 대조 문서 기록 완료')
