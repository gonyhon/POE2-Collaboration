"""전수 수집 종료 후 검증 결과와 한국어 검토 보고서를 생성한다."""
import json
import subprocess
import sys
from collections import Counter
from collect_unique_details import ROOT, OUT, load, save

def main():
    results=[]
    for script in ['collect_unique_details.py','test_unique_details.py','normalize_unique_details.py','normalize_unique_details.py']:
        command=[sys.executable,'-X','utf8','scripts/'+script]
        if script=='collect_unique_details.py':command.append('--collect')
        p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,encoding='utf-8')
        results.append({'command':command,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
        print(script,p.returncode,flush=True)
        if p.returncode:
            save(OUT/'execution_results.json',results);raise SystemExit(p.returncode)
    save(OUT/'execution_results.json',results)
    v=load(OUT/'validation.json');n=load(OUT/'normalized.json');m=load(OUT/'manifest.json')
    assert v['deterministic_repeat'] is True
    candidates=[p for p in n['pages'] if p['candidate_source']]
    reused=[r for r in m['records'] if r.get('reused_from')]
    new=[r for r in m['records'] if not r.get('reused_from')]
    counts=Counter(x['role'] for p in candidates for x in p['popups'])
    examples=[]
    for slug in ['Brynhands_Mark','Greeds_Embrace','Astramentis','Grand_Spectrum','Melting_Maelstrom','Seeing_Stars']:
        p=next((p for p in candidates if p['source']['requested_url'].endswith('/'+slug)),None)
        if not p:continue
        examples.append({'url':p['source']['requested_url'],'path':p['source']['path'],'sha256':p['source']['sha256'],
            'popups':[{'id':x['source_representation_id'],'line':x['line'],'role':x['role'],'fields':x['fields']} for x in p['popups']],
            'cultivated':p['cultivated_rows'],'embedded_examples':p['embedded_item_examples']})
    save(OUT/'representative_checks.json',examples)
    labels={}
    for p in candidates:
        for label in {f['text'].split(':',1)[0] for x in p['popups'] if x['role']=='unique_display' for f in x['fields'] if f['field']=='property' and ':' in f['text']}:
            labels[label]=labels.get(label,0)+1
    save(OUT/'property_label_coverage.json',{'denominator_pages':len(n['candidate_outcomes']),'labels':labels,'limit':'콜론 앞 원문 라벨의 페이지 수. 계산/단위 해석 완료율이 아님.'})
    lines=['# 고유 아이템 상세 전수 수집·별도 정규화 보고서','',
        '**AUDITED_PARTIAL · 기존 조회 및 운영 DB 통합 없음. 모든 새 자료는 version_unconfirmed.**','',
        '## 범위와 실제 결과','',
        f'- 기존 후보 {v["candidate_urls"]} URL / {v["source_rows"]} 출처 행을 그대로 처리했다. 출처 행은 일반 445 + Cultivated 48이며 게임 아이템 개수나 현재 표현 개수와 다르다.',
        f'- 후보 처리 결과: `{v["collection_outcomes"]}`. HTTP 성공과 상세 필드 확보 완료를 구분한다.',
        f'- 새 요청 레코드 {len(new)}개, 재사용 대표 {len(reused)}개, 저장 레코드 총 {len(m["records"])}개. 재사용 중 한국어 Grand Spectrum 1개가 후보에 포함되고 영문 고유 6개·베이스 8개는 후보 외 보충 자료다.',
        f'- 후보 페이지 팝업 역할: `{dict(counts)}`. Cultivated 원문 행 {v["candidate_cultivated_rows"]}개, 개별 아이템 예시 {v["candidate_embedded_examples"]}개를 별도 보존했다.',
        f'- 새 요청 시각(UTC): {min(r["collected_at"] for r in new)} ~ {max(r["collected_at"] for r in new)}. 대표 재사용 시각은 원래 2026-09-09 기록 그대로다.',
        f'- 최종 URL 중복 그룹 {len(n["redirect_groups"])}개. 후보/이전 출처 행 연결을 삭제하지 않는다.','',
        '## 필드별 확보율','',
        '분모는 후보 445페이지다. 아래 수치는 원문 블록/자료 확보율이며 계산 해석·공식 인증·게임 항목 완성률이 아니다. Implicit 등 정상 페이지의 표기 없음은 값 0을 뜻하지 않는다.','',
        '| 필드 | 확보 페이지 | 비율 |','|---|---:|---:|']
    names={'itemName':'이름','typeLine':'베이스 표기','property':'기본/표시 속성 블록','requirements':'요구사항 원문','implicitMod':'Implicit','explicitMod':'고유 옵션','base_metadata':'후보 상세의 직접 베이스 Metadata','embedded_item_examples':'개별 아이템 예시','cultivated_rows':'Cultivated 원문 행','unique_internal_id_verified':'확정 고유 내부 ID','calculation_fully_verified':'전체 계산 조건 확정','official_english_verified':'현행 레코드 공식 영문 확정 연결'}
    for k,x in v['field_coverage_pages'].items():lines.append(f'| {names.get(k,k)} | {x["pages"]}/{x["denominator"]} | {x["percent"]}% |')
    lines += ['', '세부 property 원문 라벨별 페이지 수는 `property_label_coverage.json`에 있다. 베이스 Metadata 8개는 재사용 베이스 페이지에 존재한다. 이를 445개 고유의 내부 ID로 대체하거나 언어/페이지 공유만으로 자동 연결하지 않았다.', '',
        '## 원문 대조와 표현 분리','',
        '대표 HTML과 검증 근거를 `representative_checks.json`에 URL·SHA·HTML 행·원문 필드·개별 예시와 함께 저장했다.',
        '- Brynhand’s Mark: 피해 범위와 공격 속도 표시, 베이스 Wooden Club 원문을 별도 유지. colourAugmented는 사이트 증강 표시 근거이며 품질과 전체 계산 확정은 아니다.',
        '- Greed’s Embrace: 일반 고유 옵션과 Cultivated mutatedMod/조건을 분리. 기존 48행과 새 상세 카드의 표현 동일성은 페이지 수준 후보로 유지.',
        '- Astramentis: Implicit과 고유 옵션을 분리하며 무기/방어 수치가 없는 것을 0으로 보충하지 않음.',
        '- Grand Spectrum: 한국어·영문 각각 Ruby/Emerald/Sapphire의 3개 원문 팝업을 유지. 단일 BaseType 링크와 Sapphire 예시를 세 표현 전체에 상속하지 않음.',
        '- Melting Maelstrom: 팝업의 회복 원문과 품질·ilvl·구체적 roll이 붙은 개별 예시 JSON을 분리. 요구 레벨과 ilvl은 서로 다른 필드.',
        '- Seeing Stars: 고유 팝업과 같은 이름의 notablePopup을 역할별로 분리. 고유 아이템 개수에 관련 노터블을 합산하지 않음.',
        '- 모든 확보 HTML에서 팝업 수·전체 텍스트·property/requirements/implicitMod/explicitMod/mutatedMod의 순서와 원문을 대조했다. Cultivated 옵션 수와 미분류 블록도 확인했다.',
        '- 추가 발견: 일부 페이지의 mutatedMod 비교표는 Cultivated 아이템 행과 다르다. UniqueItems hover를 가진 출처 행과 mutation_comparison_rows를 분리해 옵션 비교표를 아이템 표현 수에 섞지 않았다.', '',
        '## 미완료 및 추가 확인','',
        '`unresolved.json`은 모든 후보별 수집 상태, 원문 위치, 필드 부재/파싱 실패/연결 미확정을 포함한다. 모든 후보는 처리됐더라도 버전 및 게임 표현 연결이 미확정일 수 있다.',
        '- 고유 내부 ID, 일반/Cultivated 게임 관계, 일부 복수 표현의 확정 연결은 미완료. URL·팝업 순서는 출처 위치 식별자다.',
        '- 베이스 페이지 전수 확장 및 영문 페이지 전수 요청은 하지 않았다. 직접 BaseType 링크를 후속 후보로 사용할 수 있지만 팝업별 소속 확인이 먼저 필요하다.',
        '- 기본/표시 수치의 완전한 계산·품질·레벨 조건은 미확정. 숫자 토큰을 조건 없는 값으로 사용하지 않는다.',
        '- PoE2DB 무표제 영문 텍스트와 공식 영문명을 분리했다. 기존 공식 메모의 두 이름 사용 확인은 현행 레코드 인증이 아니다.',
        '- Release Version/변경 이력/예시 league는 수집본 전체의 버전 인증이 아니다. 기존 snapshot 누락 필드를 새 live로 채우지 않았다.', '',
        '## 실행·검증·보존','',
        '실제 Python: `'+sys.executable+'`.',
        '수집 명령: `scripts/collect_unique_details.py --collect` (순차, 요청 간 1초, 제한 재시도, 체크포인트 재개). 전체 실행 인자는 manifest.runs에 있다.',
        '수집/캐시 재개, 최종 테스트, 정규화의 종료 코드는 모두 0이다. 실행 명령·stdout·stderr·종료 코드는 `execution_results.json`에 보존했다. 정규화 두 번의 실질 JSON이 동일함을 확인했다.',
        f'- 검증 결과: {v["all_evidence_checks_pass"]}, 반복 결과 동일: {v["deterministic_repeat"]}.',
        f'- 보호 파일 {v["protected_files"]}개 SHA-256 전후 동일: {v["protected_unchanged"]}. raw·baseline·DB 본체·기존 정규화/조회 문서·기존 collections·대표 조사 자료를 포함하며 SQLite 임시 sidecar는 제외한다.',
        '- 격리 테스트에서 403 무재시도·연속 실패 중단·성공 캐시 재사용·공유 최종 URL의 원 요청 분리·파싱 실패·동명 표현 분리·조건 보존을 확인했다.',
        '- 초기 격리 테스트에서 캐시 없는 실행의 html 디렉터리 생성 누락을 발견해 수정한 뒤 재검증했다.', '',
        '구현 파일: `scripts/collect_unique_details.py`, `scripts/normalize_unique_details.py`, `scripts/test_unique_details.py`, `scripts/verify_unique_details.py`. 사용법과 스키마는 [README.md](README.md). 이 단계의 완료는 별도 수집·정규화·미해결 목록 생성이며 고유 아이템 정보 완성을 선언하지 않는다.']
    (OUT/'REPORT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print('보고서 생성 완료',flush=True)
if __name__=='__main__':main()
