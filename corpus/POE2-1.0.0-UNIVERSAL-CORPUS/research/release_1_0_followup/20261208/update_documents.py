"""이번 1.0 변경층 안내만 갱신. 과거 안내는 before와 기존 역사 구역에 보존."""
import hashlib,json,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
data=json.loads((ROOT/'patches/patch_1_0_0_delta.json').read_text(encoding='utf8'))
for name in ['human_corpus/SOURCE_INDEX.md']:
 dest=HERE/'before'/name
 if not dest.exists():
  dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/name,dest)

intro='''# PoE2 1.0.0 — 기존 코퍼스 보존 + 공식 공지 변경층

**2026-12-08 구현·자체 검증 완료·독립 검토 대기. 전체 AUDITED_PARTIAL 유지.**

기존 0.5.5 폴더 및 기존 Fact의 항목·식별자·원문·검증 이력은 유지한다. 1.0 근거가 있는 변경·추가·삭제/제한·개명은 별도 공지 변경층으로 읽는다. 공지 미언급을 현행 동일 확인으로 판정하지 않는다. 새로운 게임 ID를 생성하거나 이전 값을 1.0 빈칸에 복사하지 않는다.

공식 게시물의 저장 JSON에서 **66제목·1,738목록 행(정정12 포함)**을 다시 계산했다. 기존 안내2건 및 목록 밖15블록도 보존했다. JSON·SQLite·HTML·CLI에 원문과 pointer·수집 시각·부모 조건을 추가했다. 기존 공지 행 ID/부모 관계와 이름 대조표643후보(공지614행)는 유지한다. 후보는 ID·효과·판본 동일성의 확정 연결이 아니다.

- [사용법·대표 실제 명령](docs/release_1_0/README.md)
- [보고·직접 확인 범위·미검증 공백](docs/release_1_0/REPORT.md)
- [변경층 스키마](docs/release_1_0/SCHEMA.md)
- [실제 실행48회 기록](research/release_1_0_followup/20261208/queries_134413/commands.json)
- [기존 공지 색인 원본과 안내 사본](research/release_1_0_followup/20261208/before)

`scripts/search_corpus.py` 기본은 공지 검색이며 `--historical`로 기존 고급 조회를 사용한다. `node scripts/search_release.cjs`와 `1.0.0 변경 목록.html`도 같은 원문을 읽는다. 원본은 공식 공지의 판본 표기(`official_notice_labeled_1.0.0`)이며 출시 클라이언트·게임 동작의 검증이 아니다.

미확보/미검증: 1.0 클라이언트 전체 레코드·내부 ID, 새 전직 포함 전체 트리, 전체 젬 태그/호환성/레벨 수치, 전체 고유·속성·베이스 데이터, 한국어 전수 번역 및 출시 후 핫픽스. 공지에 직접 기재된 일부 값은 원문으로 읽을 수 있다. 기존 `commit_labeled_0.5.5`, PoE2DB `version_unconfirmed`, baseline `0.5`는 혼합하지 않는다.
'''
(ROOT/'README_1.0.0.md').write_text(intro,encoding='utf8')
old=(HERE/'before/README.md').read_text(encoding='utf8')
marker='## 이전 0.5.5 자료 안내 (역사 기록)'
assert marker in old
(ROOT/'README.md').write_text(intro+'\n---\n\n'+marker+old.split(marker,1)[1],encoding='utf8')
old=(HERE/'before/STATUS.md').read_text(encoding='utf8')
(ROOT/'STATUS.md').write_text(intro+'\n---\n\n## 이전 1.0 설치 및 0.5.5 이력 (보존)\n\n'+old,encoding='utf8')
old=(HERE/'before/SCHEMA.md').read_text(encoding='utf8')
(ROOT/'SCHEMA.md').write_text('# 현재 1.0 변경층 안내\n\n[공식 공지 원문·관계·검색 스키마 2](docs/release_1_0/SCHEMA.md)를 먼저 읽는다. 아래는 기존 Fact/Patch/Human/Build 설계 및 역사 스키마이며 기존 자료를 1.0으로 재판정하지 않는다.\n\n---\n\n'+old,encoding='utf8')
old=(HERE/'before/human_corpus/SOURCE_INDEX.md').read_text(encoding='utf8')
notice='''# 1.0 공식 공지 변경층 추가 (2026-12-08)

기존 범용 코퍼스의 분야·ID·원문은 유지하며, 공지 변경·추가·삭제/제한·개명만 별도 조회한다. 미언급은 현행 동일 확인이 아니다. **구현·자체 검증 완료·독립 검토 대기 / AUDITED_PARTIAL.**

[현재 사용법](../docs/release_1_0/README.md) · [원문 및 실제 조회 보고](../docs/release_1_0/REPORT.md) · [스키마](../docs/release_1_0/SCHEMA.md).

공식 제목66·목록1,738행·안내2건·별도 맥락15블록. 이름 대응643후보는 기존 공지614행을 참조하며 게임 ID·값 승계 미확정이다. 기존 분야별 조회는 `--historical`을 명시한다. 아래 분야별 완료·공백은 당시 판본의 이력이며 1.0 검증으로 승격하지 않는다. 새 클라이언트·전체 트리·세부 수치·한국어 전수·게임 적용은 미완료다.

---

'''
(ROOT/'human_corpus/SOURCE_INDEX.md').write_text(notice+old,encoding='utf8')
current=json.loads((HERE/'before/CURRENT_CORPUS.json').read_text(encoding='utf8'))
current.update(status=data['status'],corpus_status='AUDITED_PARTIAL',scope='existing_fact_layers_preserved_plus_official_notice_delta',
               source_manifest=(HERE/'sources/manifest.json').relative_to(ROOT).as_posix(),source=data['source'],
               documentation='docs/release_1_0/README.md',report='docs/release_1_0/REPORT.md',
               notice_rows=data['notice_rows'],context_rows=data['context_rows'],
               review_status='implementation_self_checked_independent_review_pending',
               original_install_manifest='INSTALL_1.0.0.json',followup_manifest=(HERE/'after_hashes.json').relative_to(ROOT).as_posix())
(ROOT/'CURRENT_CORPUS.json').write_text(json.dumps(current,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('STATUS/README/SCHEMA/SOURCE_INDEX/CURRENT 갱신; 기존 본문·설치 manifest 보존')
