"""전직 상세 수집·조사 실행 기록 및 한국어 보고서를 갱신한다. 네트워크 없음."""
import json
import subprocess
import sys
from collections import Counter
import collect_ascendancy_details as c

def main():
    commands=[]
    for script,args in [('collect_ascendancy_details.py',['analyze']),('test_ascendancy_details.py',[]),('verify_ascendancy_details.py',[])]:
        cmd=[sys.executable,'-X','utf8','-B','scripts/'+script,*args]
        p=subprocess.run(cmd,cwd=c.ROOT,capture_output=True,text=True,encoding='utf-8')
        commands.append(dict(command=cmd,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr))
        c.save(c.RESEARCH/'execution.json',commands);print(script,p.returncode,flush=True)
        if p.returncode:raise SystemExit(p.returncode)
    build_report()

def build_report():
    result=c.load(c.RESEARCH/'validation.json');dataset=c.load(c.RESEARCH/'pages.json');pages=dataset['pages']
    byurl={p['source']['request_url']:p for p in pages};cand=c.load(c.OUT/'candidates.json');manifest=c.load(c.OUT/'manifest.json')
    official=c.load(c.official.OUT/'normalized.json');rawmap={r['pointer']:r for a in ('nodes','skillOverrides') for r in official['records'][a]}
    wanted=[('Titan','시작점 대표; 인덱스 패시브 후보와 분리'),('Colossal_Capacity','기존 원문 재사용 및 양쪽 식별 근거'),
            ('Kitavan_Imprint','동명 행 1'),('Kitavan_Engraving','동명 행 2'),('Rupture_the_Flesh','Abyssal Lich override 계통'),
            ('Heat_of_the_Forge','공식 grantedSkill 중첩 자료'),('Devotion_to_the_King','hash만 일치하고 공식 ID/이름이 빈 대표'),
            ('Abyssal_Lich','Attr ID/hash 없는 클래스 맥락 페이지')]
    representatives=[]
    for slug,reason in wanted:
        page=byurl['https://poe2db.tw/kr/'+slug]
        records=[rawmap[x['pointer']] for link in page.get('official_links',[]) for x in link['candidates']]
        representatives.append(dict(reason=reason,source=page['source'],source_rows=[r for r in cand['rows'] if r['detail_url']==page['source']['request_url']],
            attributes=page.get('structure',{}).get('attribute_tables',[]),names=page.get('structure',{}).get('names',[]),
            properties=page.get('structure',{}).get('properties',[]),effects=page.get('structure',{}).get('effects',[]),
            hover_links=page.get('structure',{}).get('hover_links',[]),official_links=page.get('official_links',[]),official_records=records,
            override_ownership=[r for r in official['relations'] if r['kind']=='override' and any(x['pointer']==rr['pointer'] for side in ('original','replacement') for x in r[side]['candidates'] for rr in records)],
            site_listed=True,effect_version_equivalence='unconfirmed',in_game_verification='unverified'))
    c.save(c.RESEARCH/'representatives.json',representatives)
    role_counts={role:dict(pages=sum(p['source']['role']==role for p in pages),attribute_expressions=sum(len(p.get('official_links',[])) for p in pages if p['source']['role']==role),
        embedded_popups=sum(len(p.get('structure',{}).get('popups',[])) for p in pages if p['source']['role']==role),
        link_statuses=dict(Counter(l['status'] for p in pages if p['source']['role']==role for l in p.get('official_links',[])))) for role in sorted({p['source']['role'] for p in pages})}
    c.save(c.RESEARCH/'scope_counts.json',role_counts)
    stamps=[r['collected_at'] for r in manifest if 'collected_at' in r]
    new=[r for r in manifest if r.get('attempts')];reuse=[r for r in manifest if 'reused_from' in r]
    english=c.load(c.RESEARCH/'english_candidates.json')
    lines=['# PoE2DB 전직 패시브 상세 원문·공식 연결 근거 조사', '', '2026-09-18 · **AUDITED_PARTIAL**', '',
    '완료 범위는 저장 인덱스 후보의 한국어 상세 원문 확보와 공식 식별 근거 조사다. 한국어 전수 정규화·조회 연결·DB 병합·게임 동작 검증은 하지 않았다.', '',
    '## 사전 검토 보완', '',
    '기존 공식 INDEX.md의 7개 영역 수치와 대표 원문 pointer를 정규화/공식 원본과 대조했다. Markdown 링크는 없고 인라인 pointer들이 실제 존재한다. 필수 정보 손실은 발견하지 않았다. 기존 INDEX의 `None`은 **필드가 실제 JSON null**인 표기다. 필드 미존재, 빈 문자열, 게임상 이름·ID 없음과 같지 않다. 기존 공식 산출물을 변경하지 않고 여기에서 표기 의미를 보완한다.', '',
    '공식 자료는 `commit_labeled_0.5.5`, PoE2DB는 `version_unconfirmed`, 기존 baseline은 `0.5`로 구분한다. 공식 고정 커밋은 `bd87e6512c92b868542eddfb1ba4ea8b6dc2da36`이다.', '',
    '## 후보와 수집', '',
    f"저장 Ascendancy_class에서 제목 래퍼의 직접 자식 링크만 재계산했다. **출처 행 {len(cand['rows'])}개 / 서로 다른 상세 URL {len({r['detail_url'] for r in cand['rows']})}개 / 한국어 제목 {len({r['korean_title'] for r in cand['rows']})}종**이다. 기존 representative_evidence와 순서·이름·URL·hover가 모두 같다. 효과 본문 추가 패시브 링크는 후보에서 제외했다.", '',
    '카드 순서·제목·hover·클래스/전직 링크·문자 위치·원문 HTML을 candidates.json에 보존한다. 동명 키타바의 각인 2행은 URL과 hover가 달라 그대로 유지한다. URL/cache hash는 게임 ID로 사용하지 않는다.', '',
    f"총 저장 페이지는 **{result['saved_pages']}개**다. 인덱스 후보 209개 외에 기존 Titan 시작점 1개, 저장 인덱스의 실제 href로 찾은 Abyssal Lich 클래스 페이지 1개, 그 페이지의 실제 href로 찾은 Rupture the Flesh 1개를 대표 조사로 구분한다. 추가 대표를 209개 후보에 섞지 않았다.", '',
    f"신규 URL 응답 {len(new)}개, 기존 원문 재사용 {len(reuse)}개(Colossal Capacity·Titan). 후보 상세만 보면 신규 208개+재사용 1개다. 요청 간 기본 지연 1.2초, 순차 실행, 최대 2회 시도이며 401/403/429는 재시도하지 않는다. 이번 실제 요청은 {sum(len(r.get('attempts',[])) for r in manifest)}회, 재시도 0회·접근/HTTP 실패 0회·미처리 0개다.", '',
    '후보 상세 209개는 모두 HTTP 200이며 PassiveSkillsHash가 있는 상세 속성 표를 확인했다. 전체 212페이지 중 상세 표 확인은 211개, Abyssal Lich 1개는 **구조 미확인(structure_unconfirmed)**으로 남겼다. 이 페이지는 정상 클래스 맥락/전직 목록·SVG가 있지만 ID/hash Attr 표가 없어 패시브 상세 성공으로 세지 않는다. HTTP 200 오류 페이지 0개, 파싱 미지원 0개다.', '',
    f"UTC 수집 시각 범위는 `{min(stamps)}`~`{max(stamps)}`다. 재사용 2개의 원래 시각·바이트·해시를 유지한다. manifest는 요청/최종 URL·시각·상태·길이·SHA-256을 기록한다. 신규 응답의 attempts 원본과 최종 html 사본을 함께 저장하여 파일 수는 {result['stored_files']}개이며, 이 수를 페이지 수로 세지 않는다.", '',
    f"영어 전환 후보 {len(english)}개는 실제 저장된 언어 메뉴 href에서만 생성했다. 영어 전수 수집은 요청량을 늘리지 않고 보류하여 모두 `not_collected`다. Titan·Colossal Capacity의 기존 영어 원문 위치는 previous_local_source로 별도 참조한다. 언어 링크는 페이지 대응 근거이며 문장·효과 동일성 확정 근거가 아니다.", '',
    '## 단위를 구분한 결과', '',
    '|범위|페이지|ID/hash 속성 표 표현|내장 팝업|', '|---|---:|---:|---:|']
    for role,label in [('candidate_detail','인덱스 후보'),('representative_start','Titan 시작점'),('representative_override','Abyssal Lich 및 살점 파열')]:
        r=role_counts[role];lines.append(f"|{label}|{r['pages']}|{r['attribute_expressions']}|{r['embedded_popups']}|")
    lines += ['',f"전체 속성 표 표현 **{result['attribute_expressions']}개**, 서로 다른 명시 ID **{result['distinct_ids']}개**, 서로 다른 PassiveSkillsHash **{result['distinct_hashes']}개**. 내장 팝업 **{result['embedded_popups']}개**는 추가 스킬·관련 표현을 포함하며 고유 게임 노드 수가 아니다.", '',
    '인덱스 209개 상세에서는 208개가 ID+hash 모두 일치하는 단일 공식 nodes 후보이고 1개는 hash만 일치한다. 대표를 포함하면 양쪽 모두 일치하는 후보 210개 = nodes 209개 + skillOverrides 1개다. hash만 일치 1개와 ID/hash가 없는 클래스 맥락 페이지 1개는 별도로 남긴다. ID만 일치·서로 다른 노드를 가리키는 충돌·복수 후보·명시 ID/hash의 공식 대응 없음은 현재 관측 0개다. 해당 상태 분기는 격리 테스트로 검사했다.', '',
    '**“공식 연결 확정 후보”는 명시 식별 문자열 두 개가 하나의 출처 레코드와 일치한다는 제한된 의미**다. 효과·버전 동일성이나 인게임 검증 완료가 아니다. nodes와 skillOverrides는 별도 공간이며 대체 레이어를 적용하지 않았다.', '',
    'PassiveSkillsHash는 공식 `skill` 숫자의 문자열과 직접 비교하고 객체 key 일치 여부를 별도 기록했다. 관측된 211개 hash는 모두 공식 skill과 일치하며 같은 key 문자열도 있다. 그러나 hash만 맞는 38813은 공식 id=null/name=""이므로 숫자 일치만으로 효과/항목 동일성을 확정하지 않는다.', '',
    '## 대표 원문 대조', '',
    '|사례|사이트 ID / hash|공식 출처·판정|', '|---|---|---|']
    for r in representatives:
        slug=r['source']['request_url'].rsplit('/',1)[1];links=r['official_links']
        if links:
            l=links[0];lines.append('|'+slug+'|`'+' / '.join(l['ids']+l['hashes'])+'`|'+', '.join('`'+x['pointer']+'`' for x in l['candidates'])+' · '+l['status']+'|')
        else:lines.append('|'+slug+'|Attr ID/hash 관측 없음|클래스 목록·그림 원문; 연결 근거 부족|')
    lines += ['', '키타바의 각인은 이름이 같아도 16276과 60913의 서로 다른 공식 노드를 가리킨다. 살점 파열은 `/skillOverrides/390`이며 공식 `/classes/1/ascendancies/3/overridePairs/23352`의 대체 측으로 등장한다. 한국어 원문은 저주받은 적 처치 시 확률·최대 생명력 비율·물리 피해 조건을 표시하지만 의미 동일성 인증은 하지 않았다.', '',
    'Heat of the Forge는 `/nodes/22541`의 grantedSkill 전체 자료와 사이트 효과/hover를 별도 대조한다. 사이트는 스킬 부여 문구·스킬 링크를 제공하고 공식 자료에는 중첩 gemTabs 등이 있다. 이름/그림을 기존 젬 Corpus에 자동 연결하지 않는다.', '',
    'Devotion to the King의 사이트 ID는 AscendancyHuntress3Notable8, hash는 38813이다. 공식 `/nodes/38813`은 skill=38813이나 id=null·빈 이름이다. 이 차이를 snapshot 차이로 남기며 신규/삭제·패치 변경을 단정하지 않는다.', '',
    '대표별 source URL·시각·원문 위치·속성 행·효과 HTML·공식 raw 레코드·override 소유 근거는 representatives.json에 있다. 사이트 기재, 식별 문자열 일치, 효과/버전 미확정, 인게임 미검증을 각각 분리했다.', '',
    '## 확보 필드와 한계', '',
    '|필드|원문 조사 위치|해석 상태|', '|---|---|---|',
    '|한국어 이름|itemName 및 카드 제목/헤더|원문 표기 유지, 동명 병합 안 함|',
    '|클래스·전직|property의 링크와 Attr AscendancyID|사이트 표시명/링크이며 공식 ascendancyId 문자열로 자동 치환 안 함|',
    '|효과·수치·조건|implicitMod HTML/텍스트|HTML·순서 보존, 문장별 stat/수치 정규화 미실시|',
    '|ID·PassiveSkillsHash|속성 표와 각 tr 문자 offset|공식 후보의 ID/skill/key 비교를 분리|',
    '|연결·선행|SVG line/path와 속성|기재된 그림 연결 보존; 선행/배분 규칙 미확정|',
    '|부여 스킬·추가 팝업|newItemPopup와 data-hover 링크|내장 표현과 외부 hover 참조를 구분; CDN hover 추가 수집 없음|',
    '|언어 전환|dropdown 언어 메뉴의 실제 href|페이지 후보, 영어 미수집|',
    '|내부 stat·기타 필드|Attr 원문 행/Tags/Icon 등|내부 stat 매핑 해석 미지원; stat ID 부재를 게임에 없음으로 단정 안 함|', '',
    'pages.json은 조사용 원문 블록과 존재/미관측/해석 미지원 상태다. 모든 한국어 효과를 정규화하거나 관련 스킬 의미를 모델링한 결과가 아니다. 표의 헤더 행도 원문 행으로 보존한다.', '',
    '## 실행·검증·보존', '',
    '```powershell', "$python = 'C:/Users/gonyh/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'",
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py prepare',
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py collect',
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py add-representative --url https://poe2db.tw/kr/Abyssal_Lich',
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py collect',
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py add-representative --url https://poe2db.tw/kr/Rupture_the_Flesh',
    '& $python -X utf8 -B scripts/collect_ascendancy_details.py collect',
    '& $python -X utf8 -B scripts/report_ascendancy_details.py', '```', '',
    '위 실행은 모두 종료 코드 0이다. 초기 prepare는 이전 세션에서 완료되어 preflight.json/candidates.json을 확인했다. 수집의 실제 요청·재시도·재사용 횟수는 collection/runs.json 및 manifest.attempts, 최종 분석·테스트·검증의 실제 명령/본문/종료 코드는 execution.json에 있다.', '',
    '집중 테스트 **8개 PASS**. 정상 전수 ID/hash 독립 대조, ID/hash 충돌, nodes/skillOverrides 복수 후보, ID/hash 부재·부분 일치·대응 없음, 잘못된 출처 행/페이지 ID/원문 위치, HTTP 200 오류·인코딩 미지원, 재개 시 urlopen을 금지한 상태의 요청 0건을 검사했다. 잘못된 확정 상태나 후보 누락은 검증기가 ValueError로 거부한다.', '',
    '모든 저장 HTML(시도별 응답 포함)의 바이트 수/SHA-256, 후보와 manifest 전수 연결, 재사용 시각/해시, 원문 offset, 속성 표·팝업/효과 누락을 검사했다. 공식 후보는 생산 연결 함수를 쓰지 않고 별도 원문 표 파서와 공식 고정 원본으로 재계산했다. 실패해도 삭제하거나 게임상 적용 불가로 바꾸지 않는다.', '']
    for p in result['preservation']:lines.append(f"- 보호 기준 `{p['baseline']}`: {p['checked']:,}파일 검사, 변경 {len(p['changed'])}개.")
    lines += ['', '보호 집합은 겹치므로 합산을 고유 파일 수로 해석하지 않는다. 기존 기준 파일은 덮어쓰지 않았다. raw·DB·공식 정규화·기존 조회 코드/산출물은 그대로이며 이번 승인 문서 STATUS.md만 단계 기록을 추가한다.', '',
    '## 다음 최소 구현안', '',
    '1. 저장 원문 209개 후보와 추가 대표를 별도 scope로 유지하여 source row→page→속성 표/팝업 정규화. 본문의 추가 링크·추가 스킬 팝업을 본 노드와 합치지 않는다.',
    '2. ID/hash 두 근거·공식 공간·원문 위치를 연결 레코드에 보존. 38813처럼 hash만 맞는 항목과 Attr 없는 클래스 맥락은 미확정으로 둔다.',
    '3. Abyssal Lich의 16개 목록/그림은 209개 인덱스와 범위가 다르다. 이번 살점 파열 대표 외의 추가 override 상세 수집은 실제 링크 후보를 산출한 후 별도 승인 범위로 진행한다.',
    '4. 영어 후보와 CDN hover는 미수집 목록을 유지한다. 한국어 문장별 stat 대응·부여 스킬 안정 ID·효과 및 버전 동일성은 추가 근거가 필요하다.',
    '5. 원문 재조립·다중 팝업 분리·연결 상태 보존을 검증한 뒤 읽기 전용 조회 연결을 별도 단계로 진행한다. 이번에는 search_corpus.py와 DB를 변경하지 않았다.', '',
    '## 파일 안내', '',
    '- collection: candidates.json, html/*.html, responses/*.html, manifest.json, runs.json.',
    '- 조사: preflight.json, pages.json, official_link_candidates.json, english_candidates.json, representatives.json, unresolved.json, scope_counts.json, validation.json, execution.json, preservation_before.json.',
    '- 코드: collect_ascendancy_details.py, verify_ascendancy_details.py, test_ascendancy_details.py, report_ascendancy_details.py.', '',
    '**AUDITED_PARTIAL 유지.** 원문 수집 성공이나 식별 일치를 효과·버전·인게임 검증 완료로 확대하지 않는다.']
    (c.RESEARCH/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    (c.OUT/'README.md').write_text('# PoE2DB 전직 패시브 상세 원문\n\nAUDITED_PARTIAL · version_unconfirmed\n\n[조사·수집·검증 보고](../../research/ascendancy_detail_links/REPORT.md)\n\n후보 209행과 추가 대표 3페이지를 구분한다. HTML 원본, 요청별 manifest, 재개 실행 기록을 보존한다. 영어 후보는 미수집이며 기존 영어 원문 위치만 별도 참조한다. 정상 상세 속성 표 없는 Abyssal Lich 클래스 페이지를 패시브 상세 성공으로 세지 않는다.\n',encoding='utf-8')
    print(json.dumps(dict(report=str(c.RESEARCH/'REPORT.md'),status='AUDITED_PARTIAL'),ensure_ascii=False))

if __name__=='__main__':main()
