# 저장 한국어 목걸이 주입 레시피

**독립 검토 완료·이번 범위 마감 · AUDITED_PARTIAL**

사용자 전달 독립 판정·증거 보존 및 자체 검증과의 구분은 [마감 기록](REPORT.md#독립-검토-결과와-이번-범위-마감)을 참조하세요. 공식 노드·재료 Metadata 연결, 카드 밖 상세, 게임 적용·버전 동일성은 미완료입니다.

[전체 카드 색인](INDEX.md) · [스키마](SCHEMA.md) · [실행 보고](REPORT.md)

프로젝트 루트에서 실행합니다. 저장된 한국어 Liquid Emotions의 목걸이 주입 카드만 읽습니다. 지도 주입·주얼 제작·아이템 목록은 합치지 않습니다.

```powershell
python.exe -X utf8 -B scripts/search_corpus.py "원소 조종" --liquid-recipes
python.exe -X utf8 -B scripts/search_corpus.py "https://poe2db.tw/kr/Harness_the_Elements" --liquid-recipes --json
python.exe -X utf8 -B scripts/search_corpus.py "liquid:6b57004088ec088a:액체감정Passives:716" --liquid-recipes --json
python.exe -X utf8 -B scripts/search_corpus.py "파편" --liquid-recipes --limit 1
```

이름은 대소문자 무시 정확 일치를 우선하고 없으면 부분 일치합니다. URL·출처 행 ID는 정확 검색입니다. `--json`, `--output 파일`, 양수 `--limit`을 지원하며 다른 분야 옵션·baseline·필터와 함께 쓰지 않습니다. 표시 제한은 카드 수에만 적용하고 선택된 카드의 재료·효과·추가 조건은 전부 출력합니다. 같은 이름·같은 URL도 출처 카드 단위로 유지합니다.

원소 조종은 ‘혐오 → 혐오 → 고립’, 같은 카드 효과는 ‘적에게 걸린 원소 상태 이상 유형 하나당 피해 20% 증가’로 기재되어 있습니다. 이는 저장 사이트의 레시피이며 표시 순서의 게임상 필수 여부·실제 적용·0.5.5 동일성을 인증하지 않습니다.

892카드의 결과 연결은 페이지 링크 수준입니다. 이름·slug·hover cache hash로 공식 노드나 재료 Metadata를 만들지 않습니다. 한국어 트리/공식 후보·baseline 문구를 카드에 보충하지 않습니다. 상세 페이지·hover 본문은 이 조회층에서 미확보이며 다른 collection의 전체 보유 여부는 조사하지 않았습니다.

재실행(새 산출물만 생성):

```powershell
python.exe -X utf8 -B scripts/liquid_recipes.py --build
python.exe -X utf8 -B scripts/verify_liquid_recipes.py
```
