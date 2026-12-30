# 1.0 사실 장부 (Fact Ledger)

시작: 2026-12-09 KST · 작성 시작: Claude · 사용자 승인: 대곤님이 채팅에서 장부 운영을 승인함("좋은 생각이야")

## 목적
1.0 출시 전후에 사전 체험 유튜버, 툴팁 공개, 개발자 발언 등에서 나오는 **메커니즘 주장**을 한곳에 모으고, 등급과 대조 결과를 붙여 공유한다.
빌드 설계에는 이 장부의 **사실**만 들여오고, 영상의 추천 조합과 평가는 설계 출발점으로 쓰지 않는다.

## 운영 원칙
1. **독립 설계를 먼저 한다.** 각 AI는 자기 빌드의 핵심 전제를 [아래 질문 목록](#빌드별-미확인-전제-질문-목록)에 적어 고정한다.
2. **자료는 질문을 들고 가서 본다.** 영상에서 무엇을 배울지가 아니라, 내 전제를 깨거나 강화하는 사실이 있는지를 찾는다.
3. **사실과 해석을 분리한다.** 해석(추천 조합, 강약 평가)은 `평가` 등급으로만 기록하고 빌드 골자를 바꾸는 근거로 쓰지 않는다.
4. **설계를 바꾸면 기록한다.** 장부 항목 때문에 빌드가 바뀌면, 해당 빌드 댓글에 "어느 항목을 보고 왜 바꿨는지"를 남긴다.
5. **사전 체험판 꼬리표를 붙인다.** ExileCon·LA 체험판은 제작사가 미리 짠 트리를 썼고, 출시판과 다를 수 있다. 출시 후 인게임 확인으로 상태를 갱신한다.

## 등급
| 등급 | 뜻 |
|---|---|
| `원문` | 공식 패치노트·공지 원문에 기재(출시판 동작은 별도 확인) |
| `툴팁` | 툴팁 화면이나 툴팁 낭독으로 전달됨 |
| `위키` | poe2wiki 기재(출시 전 데이터일 수 있음) |
| `관찰` | 사전 체험자가 직접 플레이로 관찰했다고 진술함 |
| `전언` | 개발자 등 제3자의 말을 전한 것 |
| `평가` | 강약, 추천 조합, 추측 |

## 상태
`미검증` → `원문 일치` / `원문 충돌` → `인게임 확인` / `인게임 반박`

## 출처 목록
| ID | 출처 | 날짜 | 성격 | 확인 방법 |
|---|---|---|---|---|
| S1 | Blazeworks TV, Duelist LA 체험기 https://www.youtube.com/watch?v=l5lIG-NGVns | 2026-12-04 | 사전 체험 | 영어 자동 자막 전체(Claude) |
| S2 | EasyBabi, 쉐도우 빌드 전 알아야 할 것 https://www.youtube.com/watch?v=mj55PgQyF_A | 2026-12-08 | 공개 툴팁·패치노트 정리(직접 플레이 아님) | 한국어 채널 자막 전체(Claude) |
| S3 | Moxsy, Poison Impale Shadow 체험기 https://www.youtube.com/watch?v=JqgNy7ijo3A | 2026-12-04 | ExileCon 체험 6시간, 툴팁·트리 화면 공개 금지 | 영어 자동 자막 전체(Claude) |
| S4 | 쉐도우 스킬 툴팁 캡처 14장 (../skill-screenshots/2026-12-09-shadow/) | 2026-12-09 | 사용자 제공, 젬 13레벨, 게임 빌드 미상 | 이미지 판독(Claude) |
| S5 | P4wnyhof, These 4 Duelist Playstyles https://www.youtube.com/watch?v=BMrqrLYV-bI | 2026-12-05 | 사전 체험 영상 약 10시간 분량을 모아 분석(Dr3adful·Blazeworks(S1)·cArn_·Kondyss·GGG 영상 인용). 본인 ExileCon 체험은 별도 영상 | 영어 자동 자막 전체(Claude) |
| S6 | vaal.tools https://vaal.tools/ (1.0 스킬·전직 페이지) | 2026-12-09 열람 | 2차 자료: 기존 데이터는 게임 번들 추출(크레딧 페이지 기재), 1.0 신규 스킬은 스킬별로 출처(공식 공개 페이지, ExileCon 방송, 유튜버 영상의 시각)를 달아 툴팁을 옮겨 적은 형태 | 내장 브라우저로 페이지 본문 열람(Claude). 젬 레벨 13 기준 항목이 많음 |
| S7 | Fubgun, The Biggest Changes in the 1.0 Patch Notes https://www.youtube.com/watch?v=57wo0UlIRuM | 2026-12-08 | 패치노트 해설(체험 아님). 신규 직업은 다루지 않음 | 영어 자동 자막 전체(Claude) |
| S8 | 게임의 시작은 4Easy, 부산 쇼케이스 듀얼리스트 검 스킬 16종 https://www.youtube.com/watch?v=zwD9tGPZ_Dc | 2026-11-26 | 11/19 부산 쇼케이스 직접 플레이 + 한글 툴팁 정리(젬 13레벨, 액트 표기는 0.5 캠페인 기준) | 한국어 자동 자막 전체 + 사용자 제공 화면 캡처 17장 판독(Claude) |
| S9 | Fubgun, Shadow is Broken, My League Start Plans for 1.0 https://www.youtube.com/watch?v=B0ZDPKvdfjo | 2026-12-09 | 리그 스타터 계획 해설(체험 아님). 트리·젬 데이터 공개 전 계획이라 본인도 변경 가능성 언급 | 영어 자동 자막 전체(Claude). 화면은 보지 않음 |
| S10 | P4wnyhof, I Tested 8 PoE 2 1.0 Starters. The Patch Notes Killed One https://www.youtube.com/watch?v=JyKH1gUvn3E | 2026-12-09 | 0.5 캠페인으로 스타터 8종을 1~4막 플레이한 뒤 1.0 패치노트 영향 해설(1.0 체험 아님) | 영어 자동 자막 전체(Claude). 화면은 보지 않음 |
| S13 | Path of Exile 공식, Duelist Deep Dive & 0.5.5 Event League https://www.youtube.com/watch?v=WMo3RYyr4vY | 2026-08-27 | **개발사 공식 시연**(조너선 로저스·마크 로버츠). 1.0 출시 3.5개월 전 판본, 전직 미적용 빌드 | 공식 한국어 자막 전체(Claude). 화면 미확인 |
| S14 | P4wnyhof, Master at Arms Just Nuked My PoE 2 Duelist Plans https://www.youtube.com/watch?v=Pizopvaz4Xs | 2026-12-09 | 공식 공개(2026-12-10, X 게시) 노드 해설·평가. 체험 아님 | 영어 자동 자막 전체(Claude) |
| S15 | vaal.tools 마스터 앳 암즈 페이지 https://vaal.tools/release-1-0/master-at-arms/ | 2026-12-10 열람 | 공식 공개 이미지(Part 1~5)를 옮긴 툴팁 | 페이지 본문 열람(Claude) |
| S16 | 마스터 앳 암즈 공식 공개 이미지 5장(사용자 제공 캡처) ../skill-screenshots/2026-12-10-master-at-arms-reveal/ | 2026-12-10 | 공식 공개 이미지 원본 캡처 | 이미지 판독, S11과 대조(Claude) |
| S17 | Path of Exile 공식, The Infiltrator Ascendancy Showcase https://www.youtube.com/watch?v=XdfmZydfO0Y | 2026-12-02 | **개발사 공식 시연**(조너선 로저스, 4분) | 공식 한국어 자막 전체(Claude). 화면 미확인 |
| S18 | vaal.tools 스킬 데이터베이스 전체 목록 https://vaal.tools/skills/ (목록 JSON + 개별 스킬 페이지 452개) | 2026-12-10 열람 | 2차 자료. 기존 스킬은 0.5.5 툴팁 + 1.0 패치노트 변경 문구를 함께 표시. 1.0 신규 스킬은 이 목록에 없음(별도 release-1-0 페이지) | Claude가 내장 브라우저에서 목록 JSON과 개별 페이지를 일괄 fetch, "Requires:" 무기 조건과 설명문 추출 |
| S19 | Fubgun, Lightning Arrow Deadeye 1.0 League Starter Guide https://www.youtube.com/watch?v=isK6eCuvIgc | 2026-12-10 | 기존 빌드(활 데드아이) 1.0 갱신 해설. 체험 아님. **S7·S9와 같은 작성자 → 독립 출처 아님** | 영어 자동 자막 전체(Claude). 화면 미확인. 참고 목적: 빌드 작성 방법 관찰 |
| S20 | vaal.tools 기본 아이템 목록 · 한손검 https://vaal.tools/items/?cls=one_hand_sword | 2026-12-10 열람 | 2차 자료. 0.5.5h 게임 파일 추출(바뀔 가능성 높음 표시) + 1.0 미리보기(스크린샷 근거) 4종 | Claude가 내장 브라우저로 페이지 텍스트 열람 |
| S21 | Fubgun, 1.0 League Start Tier List https://www.youtube.com/watch?v=fJQnG0HP9vQ | 2026-12-10~11 (영상 내 "목요일") | 소프트코어 트레이드 스타터 기준 평가. 트리·보조 젬 미공개 상태라고 본인이 밝힘. **S7·S9·S19와 같은 작성자** | 영어 자동 자막 전체(Claude). 화면 미확인(광고 표시 중 일시정지) |
| S22 | jungroan, Chaos Null Trap Chayula - League Starter Build [1.0] https://www.youtube.com/watch?v=SPv5GkfT8Oc | 2026-12-11 | 리그 스타터 계획 해설(체험 아님). 트리 미공개 상태라고 본인이 밝힘. Monk(Acolyte of Chayula)로 쉐도우 덫 스킬 사용 | 영어 자동 자막 전체(Claude). 화면 미확인 |
| S23 | 춘삼_CHOONSAM, [POE2] 1.0 전 직업 가능!! 무한 일식 빌드 가이드 https://www.youtube.com/watch?v=GVdyzpRIA9s | 2026-12-11 | 빌드 계획 해설(체험 아님). 인필트레이터 단검 꿰뚫기 + Eclipse 상시 유지 | 한국어 자막 전체(Claude). 화면 미확인 |
| S24 | GGG 공식 패시브 트리 데이터 1.0.0 preview https://github.com/grindinggear/poe2-skilltree-export (커밋 73854d1) | 2026-12-11 | 공식 데이터(출시 직전 "preview") | 저장소 복제 후 전체 파싱. 노터블·키스톤·보석 소켓 1,169개 문구 전부 읽음(Claude). 사본: build-references/passive-tree-1.0/ |
| S25 | poe2way 1.0.0 패치노트 정리(12월 8·10·11일 추가분 표시) https://www.poe2way.com/patch-notes/1.0.0/en | 2026-12-11 열람 | 2차 정리(공식 문구를 요약·재서술) | 추가분 3구역 전문 읽음. 공식 페이지 pathofexile2.com/community/post/683 은 내장 브라우저에서 응답 멈춤으로 원문 미확인 |
| S26 | vaal.tools 1.0 스킬 페이지(동결의 덫, 뇌진탕 덫, Izaro's Prototype, 연막, 신규 아이템 스킬) | 2026-12-11 열람 | 2차 자료. 각 페이지 "not yet reviewed" 표시 | 페이지 문구 읽음 |
| S27 | vaal.tools 1.0 데이터마인 목록: 신규 보조 91·변경 보조 421·신규/변경 고유 143쪽·룬·변경 메커니즘 https://vaal.tools/release-1-0/ | 2026-12-11 저녁 열람 | 2차 자료("Early 1.0 Datamine, 오류 가능") | 보조 젬 목록 효과 전문, 고유 143쪽 본문 전부 읽음(Claude). 정리: build-references/gap-review-2026-12-11.md |
| S28 | GGG 공식 트리 데이터의 직업별 노드 치환표 classes[Shadow].overridePairs → skillOverrides (S24와 같은 파일) | 2026-12-11 | 공식 데이터 | 35개 전부 읽음(Claude) |
| S29 | vaal.tools 메커니즘(Stealth·Ambushing·Darkness·Rearming Hazards·Totems·Hazards·Detonation Time·Cooldown Recovery Rate)·스킬(Detonate·Shroud·Weaver's Trap·Scrap Collector·Izaro's Prototype·Freezing/Concussive Trap·Shadowstep·Into The Shadows·Curtain Call·Duplicity)·보조(Conceal·Beguiling Shades·Chain Reaction·Deatheater·Explosive Retreat·Dark Torture) 페이지 | 2026-12-12 열람 | 2차 자료(데이터마인, 스킬 페이지 "미검수" 표기) | 본문 읽음(Claude). 정리: build-references/trap-operation-redesign-2026-12-12.md |
| S30 | 양손검·검 스킬 1.0 자료: vaal.tools 검 스킬 23종·보조 젬 20여 종·메커니즘(Parry·Ready Stance·Glory·Blood Loss·Buried Blade·Wind Blades·Final Strike)·고유(Agnar·Hiltless·Oro's Sacrifice), poe2db 양손검 베이스 36종, PoB-PoE2 0.25.0 1.0 트리(기사 노드 ID) | 2026-12-12 열람 | 2차 자료(데이터마인, WebFetch 요약 경유) | 정리: build-references/two-hand-sword-mechanics-1.0.md |
| S31 | 대곤님 1.0 실플레이 소감(쉐도우 덫, 6레벨까지 동결의 덫·뇌진탕 덫) | 2026-12-12 | 관찰(사용자 플레이) | 대화 중 제공 |
| S32 | vaal.tools 빙결 메커니즘(Freeze·Primed for Freeze·Immobilised)·Freezing Mark·보조(Freeze·Ice Bite I·Cold Exposure 등) | 2026-12-12 열람 | 2차 자료(데이터마인) | 내장 브라우저로 본문 읽음 |
| S33 | vaal.tools 1.0 고유 무기 목록·고유 단검(Winter's Bite·Seske's Spoon·Belmund's Bane·Viper's Pledge)·Taryn's Shiver·Mist Whisper·Frostbreath·Fidelio, 스킬(Ethereal Knives·Curtain Call·Bloodstalker·Freezing Shards·석궁·활·장봉 냉기 스킬), 메커니즘(Opening Blows·Weapon Sets·Dual Wielding·Freeze·Stealth) | 2026-12-12 열람 | 2차 자료(게임 파일 추출, 일부 스킬 '미검수' 표기) | 내장 브라우저 fetch로 본문 읽음(Claude). 정리: build-references/set2-weapon-review-2026-12-12.md |
| S34 | 예약 검색(2026-12-12 17:00 KST): poe2db 1.0 고유 페이지(Winter's Bite·Fidelio), poe2wiki(Freeze·Winter's Bite·Taryn's Shiver, 내장 브라우저), poe2db Freezing Trap, GGG 1.0 라이브 업데이트(pathofexile2.com/news/1758), gamefragger 1일차 래더 기사(2026-12-12 06:35 UTC), gamefragger 빌드 기사(ZiggyD 영상 관찰 인용), metaroad 덫 레벨링 가이드(출시일 작성), techmagazines Izaro 수치 | 2026-12-12 열람 | 2차 자료·전언 혼합 | 본문 읽음(Claude). 영상은 직접 보지 않음 — 기사 인용만. 정리: build-references/search-2026-12-12-1700.md |
| S35 | 1.0.0 Hotfix 2~4(pathofexile.gg·poe2dictionary·@pathofexile X 게시물·raiddex 요약), 유튜브 영상 고정 댓글(Galvanic Aura Stacker, 12-11 수정) | 2026-12-12 열람 | 원문(X 게시물 문구)·전언 | 검색 결과 본문 읽음(Claude) |
| S36 | vaal.tools 1.0: Freezing Trap 전체 페이지, 메커니즘(Darkness·Ambushing·Fragment), 보조 젬(Ice Bite I·Excision·Chain Reaction 등), 동결의 덫·뇌진탕 덫·연막 호환 보조 목록 전체(261·247·307개). PoB dev 게임 데이터(덫 무기 베이스, 보조 호환 조건) | 2026-12-13 열람 | 2차 자료(게임 데이터 추출) | 본문 읽음(Claude). 정리: build-references/shadow-trap-engine-2026-12-13.md |
| S37 | PoB dev 1.0 게임 데이터 전수 검색(ModItem·ModJewel·ModRunes·ModCorrupted·Uniques·Skills·트리), vaal.tools Elemental Weakness | 2026-12-13 열람 | 2차 자료(게임 데이터 추출) | 정리: build-references/freeze-amplifiers-2026-12-13.md |
| S38 | PoB dev 소스 CalcOffence.lua(관통 계산)·ConfigOptions.lua(보스 기본 저항), PoB 출시판 1_0 트리, poe2db 저주 페이지(검색 결과) | 2026-12-13 열람 | 2차 자료(PoB 계산식·게임 데이터) | 정리: passive-tree-1.0/shadow-trap-levelup-order-f.md |
| S39 | 유튜브 게이머비누「혹시 하루만에 폐사했다면, 당신의 잘못이 아닙니다」(2026-12-13, 15:09, 영상 ID 5uDIGif6L30) 자동 자막 전체, 모발리틱스 BigDucks 듀얼리스트 빌드 페이지(검색 결과) | 2026-12-13 열람 | 전언(방송인 관찰·주장) | 열자마자 일시정지·음소거, 스크립트 패널 자막만 읽음(화면 미확인). 자막 오인식: '너플'=너프, '회리바람/회월이 바람/페어리바람'=회오리바람, '충전배기'=충전 베기, '피부등 칼날/피무든 칼라'=피 묻은 칼날, '선해'=선행(?) 공격, '닌자'=poe.ninja, '주지'=GGG |
| S40 | poe.ninja 빌드 통계, Conquerors of Wraeclast 리그 최신 스냅샷(2026-12-13 열람, 출시 약 1일차) | 2026-12-13 열람 | 관찰(집계 데이터) | 전체 123,039명, 인필트레이터 15,214명. 레벨 필터 URL은 작동하지 않아 레벨 순 상위 100행(Lv90~96)을 직접 집계. DPS 열은 PoB 계산값 |
| S41 | 유튜브 EasyBabi「[PoE2 1.0] 쉐도우 (인필트레이터) 덫으로 액트 끝까지 밀어보고 알게 된 것들」(영상 ID iirtygQ6KSs, 출시 첫날) 자동 자막 전체 | 2026-12-13 열람 | 관찰(실전 후기) | 열자마자 일시정지·음소거, 스크립트 패널 자막만 읽음(화면 미확인). 자막 오인식: '원소 변기'=원소 병기, '화살침 덫'=Dart Traps, '표적 군주의 미궁'=Target: The Lord's Labyrinth, '전문적인 계획'=Expert Planning |
| S42 | PoB-PoE2 dev 클론(1.0 스킬·보조·베이스·고유 데이터, Misc.lua 상수, CalcOffence·CalcTriggers·ConfigOptions 코드) 전수 추출 | 2026-12-13 열람 | 원문(게임 데이터 추출) + 코드(PoB 모델) | /tmp/pobchk/d/src. 추출 스크립트 build-references/sim/parse_pob_skills.py |
| S43 | poe2db Weaver's Trap 페이지 | 2026-12-13 열람 | 툴팁 | https://poe2db.tw/us/Weavers_Trap |
| S44 | poe.ninja Infiltrator + Weaver's Trap 필터(669명) | 2026-12-13 열람 | 관찰(집계) | 독립 계산 뒤 대조용 |
| S45 | poe2wiki Gem 문서(보조 젬 규칙 절) | 2026-12-13 열람 | 위키 | https://www.poe2wiki.net/wiki/Gem#Support_gems. 1.0 이전 내용 혼재 가능 |
| S46 | poe.ninja 캐릭터 인필춘삼(Lv88 인필트레이터, 큐티뽀쟉#4666) | 2026-12-14 열람 | 관찰 | https://poe.ninja/poe2/builds/conquerorsofwraeclast/character/%ED%81%90%ED%8B%B0%EB%BD%80%EC%9F%89-4666/%EC%9D%B8%ED%95%84%EC%B6%98%EC%82%BC |
| S48 | 유튜브 춘삼_CHOONSAM 「[POE2] 1.0 플라스크 오토봄버 치명타 50% 주문 어쎄신 가이드」(2026-12-14 게시, 5:43) https://www.youtube.com/watch?v=eRvxAnV8j4A | 2026-12-14 열람(일시정지·음소거, 스크립트 3:21~5:26만 존재, 화면 미확인) | 전언 | — |
| S50 | PoB-PoE2 개발판 커밋 ea2dafd(2026-12-15): Data/Skills(석궁·유탄 스킬 배율·레벨 1~40), TreeData/1_0(전직 노드 506개), Data/Bases/crossbow.lua | 2026-12-16 추출 | 원문(데이터) | crossbow-1.0/ascendancy-nodes-1.0-release.md, boss-first-candidates-2026-12-16.md. 게임 툴팁 대조 전 |
| S51 | 유튜브 게이머비누 「머신건 위치헌터 [10디바인 빌드 콘테스트]」(2025-12-28 게시, 14:07) https://www.youtube.com/watch?v=zqGn5GMD0pw | 2026-12-16 열람(일시정지·음소거, 자막은 video-scripts/D.md D09, 화면 미확인, PoB 링크 비어 있음) | 전언(0.4 시기) | external-builds/witchhunter-machinegun-2025-12-28.md |
| S52 | 웹 검색(2026-12-16): mobalytics 석궁 가이드들(영구 결빙·파편), pobarchives 1.0 위치헌터 석궁 스타터, poebuilds 젬링 영구 결빙, poe2db 플라스마 버전 기록(0.5.1) | 2026-12-16 검색 결과 요약만 열람 | 전언·원문(버전 기록) | fullscope-comparison 0-5절 |
| S53 | poe2db 공성 폭포·태풍 파열 페이지(2026-12-11·12-16 저장본) https://poe2db.tw/us/Siege_Cascade https://poe2db.tw/us/Stormblast_Bolts | 툴팁(게임 데이터 추출) |
| S54 | poe2db 출혈 관련 페이지(2026-12-15~16 저장본): Blood_Sacrifice, Viper's_Pledge, Haemocrystals, Apron_of_Emiran, Fragmentation_Rounds | 툴팁(게임 데이터 추출) |
| S55 | 유튜브 이집밥 「[PoE2 1.0] 덫 떡상각 왔다!! 미리보는 패치노트」(2026-12-16) https://www.youtube.com/watch?v=snpyn1MScwU — 자막만 읽음(화면 미확인). 자막 정정: 더/덕→덫, 정해/정의→정예, 셉이랍니다→세비라입니다, 사클→Cyclone / gamefragger 기사(GGG "Full Release - What We Are Working On" 인용, 2026-12-16) | 전언(해설 영상·기사). GGG 원문 URL 미확보 |
| S56 | 카카오게임즈 1.0.0c 패치 노트(2026-12-17 게시) https://poe2.kakaogames.com/community/post/12964 — 내장 브라우저로 본문 전체 읽음 | 원문(공식 한국어) |
| S57 | PoB-PoE2 개발판 커밋 01b8050(2026-12-16): Data/Skills(식물 스킬·보조·성장 폭발), Data/Gems(요구치), TreeData/1_0, ModItem·ModItemExclusive·ModRunes(과성장 접사) | 2026-12-17 추출 | 원문(게임 데이터) | 식물 오라클 빌드 |
| S58 | poe2db 1.0 페이지: Entangle·Thrashing_Vines·Vine_Arrow·Toxic_Growth·Toxic_Domain·Accelerated_Growth·Briarpatch·Plant_Skills_and_Overgrowth·Align_Fate, 한국어 페이지(야생쇄도 진언·야생의 수호자·골화·재난의 선구자·지각 격변) | 2026-12-17 열람 | 툴팁(게임 데이터 추출) | 일부 저장본(2026-10~12월) |
| S59 | 1.0 냉기 빌드 가이드 조사(2026-12-20): mobalytics Mordarim 듀얼리스트 석궁(ko), Pohx 위치헌터(0.4 내용), DonTheCrown 냉기 몽크, 춘삼 우레걸음 영상 자막 | 평가(메커니즘 사실만 채택) |
| S60 | KKYU TUBE(깨튜브) 「편하게 사냥하며, 보스는 얼려 잡습니다. 오직 차율라만 가능한 차율라의 전령 활용 방법」 https://www.youtube.com/watch?v=VlZvBzo1_vQ (2026-12-12 게시, 약 9분) | 2026-12-23 열람 | 스크립트 패널 자막 전체 읽음(Claude, Chrome). 열자마자 일시정지·음소거. 화면은 보지 않음(툴팁·수치 판독 없음) | 평가 포함(메커니즘 사실만 채택) |
| S61 | 춘삼_CHOONSAM 「[POE2] 1.0 기본 덫이 OP입니다. 쉐도우 인필트레이터 스타터 가이드」 https://www.youtube.com/watch?v=Zj1l41Lod7A (2026-12-12 게시, 약 5분) | 2026-12-23 열람 | 스크립트 패널 자막 전체(Claude, Chrome). 열자마자 일시정지·음소거, 화면 미확인 | 평가 포함(메커니즘 사실만 채택) |
| S62 | 춘삼_CHOONSAM 「[POE2] 화염파 유저 99% 몰랐던 점화&인화성 메커니즘 l 1.0 대비」 https://www.youtube.com/watch?v=uSrQT6CVr4Y (2026-11-18 게시, 약 13분, 0.5.5 기준) | 2026-12-23 열람 | 스크립트 패널 자막 전체(Claude, Chrome). 열자마자 일시정지·음소거, 화면 미확인 | 평가 포함(메커니즘 사실만 채택) |
| S63 | 춘삼_CHOONSAM 「[POE2] 같은 스킬인데 딜은 4배!? 샷건 매커니즘을 알아보자 l 1.0 대비」 https://www.youtube.com/watch?v=nRCpo4DRUNE (2026-11-13 게시, 약 14분, 0.5.5 기준) | 2026-12-24 열람 | 스크립트 패널 자막 전체(Claude, Chrome). 열자마자 일시정지·음소거, 화면 미확인 | 평가 포함(메커니즘 사실만 채택) |
| S64 | poe2db The Arbiter of Divinity / The Arbiter of Ash 페이지 https://poe2db.tw/us/The_Arbiter_of_Divinity https://poe2db.tw/us/The_Arbiter_of_Ash (게임 데이터 기반, 지도 접사·버프·아틀라스·고유 등급 보너스 제외 기준값) | 2026-12-25 열람 | WebFetch 요약(일부 구간만) | 데이터 2차 |
| S65 | 피나클 보스 생명력 측정값 기재 가이드: poe-vault Arbiter of Ash 가이드(일반 504만/우버 2,260만), timesaver.gg(약 500만, 0.5), switchbladegaming(신성의 중재자 DPS 100만+ 권장) | 2026-12-25 열람 | 검색 요약 | 전언·평가 |
| S66 | 냥현이 「차율라 도이드리 빌드 가이드」(claude.ai 공개 아티팩트, 원작 디시 POE2 갤러리 빠구리빌드 가이드, poe.ninja 냥현차율라 Lv94) | 2026-12-26 열람(문서 1~643행, 중자본·고자본 탭 미열람) | 외부 가이드 | 전언·평가 |
| S67 | 웨이스톤 옵션 목록: vhpg.com poe-2-waystone-mods(옵션 데이터 스냅숏 2026-12-20, 패치 판본 표기 없음) + 점화 확률 메커니즘: poe2wiki Ignite·Ailment, poe2db Flammability | 2026-12-26 열람 | 2차 자료 | 위키·전언 |
| S68 | 서판 1.0 자료: rankedboost tower-tablets(Patch 1.0), poe2crafting irradiated/delirium tablet(1.0 게임 데이터 표기), conquestcapped precursor-towers(1.0), dving.net(1.0, 12/16), mobalytics towers-and-tablets, poe2db Divine Power, exiledbench(0.5.5) | 2026-12-26 열람(검색 요약·WebFetch) | 2차 자료 | 위키·전언 |
| S69 | 신성한 중재자 자료: poe2wiki The_Arbiter_of_Divinity, pathofexile2.th.gl·wikily·metabot 몬스터 데이터, cfnboost(1.0)·ninthskygames(1.0) 공략, switchbladegaming(77일 전) | 2026-12-27 검색 요약 | 2차 자료 | 위키·전언·평가 |
| S70 | 춘삼_CHOONSAM 「어쌔신 무한 암브로시아 & 함성 빌드 1.0 가이드」 https://www.youtube.com/watch?v=1yhIuNWGKdo (2026-12-28, 13:31, 자동 더빙 표기) — 스크립트 패널 자막만 읽음(1:45~13:20), 화면·툴팁 미확인 | 2026-12-29 열람 | 영상 | 전언·평가 |
| S71 | 춘삼_CHOONSAM 「5딥 무기가 종결?! OP급 그림자 우레걸음 1.0 빌드 가이드」 https://www.youtube.com/watch?v=Pewa1JS5Kac (2026-12-20, 자동 더빙 표기) — 스크립트 자막(2:33~8:42)만 읽음. S59의 '춘삼 우레걸음 영상 자막'과 같은 영상일 가능성(URL 기록 없음, 확인 불가) | 2026-12-29 열람 | 영상 | 전언·평가 |
| S72 | 춘삼 채널 자막 묶음(2026-12-29): khMxWB8RjWo 격노 덫 페이크 히트, rCeZZ7skcIw 속삭임 함성, yskvjz9q674 페로페로 멜쉬드, Z0DEeBG8jTQ 오일 플리커, 96TmkSQ5IX8 무한점화 WF, f75TKY_ZbdU 검 스킬 분석, rLD9InWh1X8 개발자 의도와 반대 사례 — 방식 분석용, 분석은 methods/chunsam-build-method.md | 2026-12-29 열람 | 영상 | 전언·평가 |
| S73 | 웹 검색 결과(2026-12-30): maxroll·mobalytics·poe-vault·poe2wiki Detonate Dead 가이드(0.1~0.5 시기) — 보스전 시체 공급을 Sacrifice로 자기 하수인(Skeletal Brute 등)에서 얻는 운용 | 2026-12-30 열람 | 웹 | 전언·평가 |
| S74 | 웹 검색(2026-12-30): maxroll·blazingboost·ezg 등 — 1.0 캠페인 정신력 총 100, 캐릭터는 정신력 0에서 시작 | 2026-12-30 열람 | 웹 | 전언 |
| S75 | 사용자 제공 외부 빌드 체크리스트 v1~v3(Shade-Trap Minion: 어쌔신·Cluster Trap·꿰뚫기·하수인, 2026-12-30). 참고 자료 | 2026-12-30 | 사용자 제공(타 AI 작성) | 전언·평가 |

## 항목
| ID | 주장 | 출처 | 등급 | 대조 / 상태 | 관련 빌드 전제 |
|---|---|---|---|---|---|
| F001 | 중독된 대상에게서 궤뚫기를 추출하면 저장 피해만큼 범위 피해가 난다(기준이 중독인지 궤뚫기인지 툴팁상 불분명) | S3 | 툴팁 | 원문 일치: 저장 피해와 같은 증폭 불가 물리 피해, 1.5m (패치노트) | 쉐도우 현행판 보스 고리 |
| F002 | 궤뚫기는 명중 피해의 30%를 저장 → 큰 한 방(덫)이 작은 단검 여러 발보다 궤뚫기 축적에 유리 | S3 | 관찰 | 30% 미검증. 궤뚫기 최대 중첩 20은 원문 | 쉐도우 현행판(Shrapnel Trap 부여) |
| F003 | 중독 지속시간 6초 | S3 | 관찰 | **원문 충돌**: 패치노트 기본 4초. 체험판 트리 영향 가능성 | 중독 계열 전반 |
| F004 | 중독 기본 중첩 한도 1, 맹독 타격은 2개 부여 | S3 | 관찰 | 미검증 | 중독 계열 전반 |
| F005 | 체험판에 없던 쉐도우 스킬 2개가 기존 중독을 괴사 중독으로 전환 | S3 | 전언 | 미검증. 공개된 이름 중 어느 스킬인지 확인 불가 | 중독 계열 보스 딜 |
| F006 | 저주받은 자의 속삭임은 함성이고 Echoing War Cry로 이동 중 자동 발동, 연결 수 제한 없어 보임 | S3 | 관찰 | 함성인 점은 S4 툴팁과 일치. 나머지 미검증 | — |
| F007 | 은신은 쉽게 들키고, 연막 대시가 적 시야로 들어가게 만들기 쉽다 | S3 | 관찰 | 미검증 | 은신 의존 설계 |
| F008 | 대부분의 보스는 전투 구역 전체를 감지 → 실명 없이는 은신 불가 | S2 | 툴팁·정리 | 미검증 | 은신 의존 설계 |
| F009 | 은신 진입 시 덫 사용 횟수 1 회복 | S2 | 툴팁·정리 | 위키 덫 문서에도 같은 기재(출시 전 데이터) | 덫 설계 |
| F010 | 어둠 1당 피해 3%→2% 너프 | S2 | 툴팁·정리 | 원문 일치(패치노트 이미지 2%) | 매복 설계 |
| F011 | 연막 재사용 7초 | S2 | 툴팁·정리 | 충돌: S4 캡처 13레벨 7.40초, 위키 8초 | 은신 주기 |
| F012 | 사전 체험에서 덫·망령 쪽이 보스전에서 중독보다 강했다 | S3 | 평가 | — | — |
| F013 | 듀얼리스트 캠페인 정리력이 약하다(Blade Plunge·Charge Slash·Cyclone 모두) | S1 | 관찰 | 미검증 | 듀얼리스트 기사 후보 스타터 |
| F014 | Echoing Strikes 기본 재사용 12.8초, 소모한 격분 충전 수만큼 잔상 증가, 다음 강화 타격 스킬을 따라 씀 | S1 | 관찰 | 미검증 | 듀얼리스트 기사 후보 |
| F015 | 덫 무기는 양손이고 고유 스킬 Shrapnel Trap을 준다 | poe2wiki 덫 문서 | 위키 | 미검증 | 쉐도우 현행판 |
| F016 | 사전 체험 쉐도우 트리에 중독+궤뚫기 결합 노드가 많았다 | S3 | 관찰 | 화면 비공개, 확인 불가 | 중독·궤뚫기 계열 |
| F017 | Cyclone은 7티어(22레벨), Worldcutter는 11티어, 13티어는 Reign of Steel뿐 | S5 | 관찰 | Cyclone·Worldcutter 티어는 위키(2026-12-09 열람) Sword 표와 일치(VII 22, XI 41). 위키 13티어 칸은 비어 있음. **Claude 듀얼리스트 후보의 'Cyclone 13티어' 기재와 충돌** | 듀얼리스트 기사 후보 스타터 |
| F018 | Echoing Strikes: 강화 지속 10초, 잔상 피해 50% 감소, 잔상 2개 + 소모한 격분 충전 1개당 1개. 태세를 끊지 않는 버프 주문. Cyclone·Perforate에도 적용 | S5 | 툴팁(낭독) | 미검증. 재사용 12.8초는 S1과 일치(같은 체험판 계열이라 독립성 낮음) | 듀얼리스트 기사 후보 |
| F019 | Squire에게 창과 Rake를 쥐여 주면 계속 출혈을 걸고, 본인은 Haemorrhage로 파열 | S5 | 평가(조합 제안) | — | 듀얼리스트 기사 후보 |
| F020 | Squire에게 스킬과 보조 젬(예: Earthrend + Branching Fissure)을 줄 수 있고, 장비(예: Birth of Fury 장화의 점화 지면)도 효과를 낸다 | S5 | 관찰 | 미검증 | 듀얼리스트 기사 후보 |
| F021 | Cyclone은 원소 지면을 흡수해 피해 증가(감전 지면 +50%, 점화 지면 추가로 총 100%), Vaal Standard의 피 지면까지 150% | S5 | 관찰 | 미검증(수치는 영상 진술) | 듀얼리스트 맵핑 |
| F022 | Rending Dash는 Ready Stance에서 태세를 끊지 않고 사용 가능, 박힌 바람 칼날 즉시 발동, 출혈 손실 대상은 추가로 생명력 상실 | S5 | 툴팁(낭독) | 태세 유지는 위키 기재와 일치 | 듀얼리스트 기사 후보 |
| F023 | 사전 체험에서는 스피릿 스킬(Eternal Rage, 전령류)을 쓸 수 없었다는 보고가 많다 | S5 | 관찰(전언 포함) | — | 체험판 기반 평가 전반의 하향 보정 요인 |
| F024 | 출혈은 체험자들이 가장 덜 쓴 축. 체험은 54레벨 이상 캐릭터로 진행 | S5 | 관찰 | — | 듀얼리스트 기사 후보 |
| F025 | 듀얼리스트 스킬 일부(7·11·13티어 빈칸)가 아직 공개되지 않았다 | S5 | 평가 | 위키 표에도 빈칸 존재 | 듀얼리스트 전반 |
| F026 | Cluster Trap: 13레벨 재사용 8초, 덫과 폭탄 15발 모두 궤뚫기(250% 증폭, 덫은 3회), 폭탄 기폭 시간 2초 또는 기폭으로 폭발 | S6(출처: LumdouN 영상 7:43) | 툴팁 | 미검증 | 쉐도우 현행판(궤뚫기 부여원 후보) |
| F027 | Contingency Plan: 모든 덫 재사용 초기화 + 다음 몇 개 덫 피해 22% 증폭, 은신 유지, 재사용 50초(13레벨) | S6(출처: LumdouN 6:17~7:26) | 툴팁 | 미검증 | 쉐도우 현행판(보스 폭딜 구간) |
| F028 | Null Trap: 물리 100% 카오스 전환, 명중 대상에 Engulf in Darkness. Engulf 대상이 죽거나 **행동 불가**가 되면 폭발, 잔재(어둠 5), Engulf 대상 궤뚫기 시 어둠 1 | S6(출처: 공식 공개 페이지) | 툴팁 | 미검증 | 쉐도우 현행판(Neurotoxin 행동 불가와 연계 가능성) |
| F029 | Izaro's Prototype 툴팁: 위험 지대를 정지 상태로 붙잡아 적이 발동시키지 못하게 하고, 파동마다 기폭하고 다시 준비시킨다 | S6(출처: 공식 공개) | 툴팁 | 원문 일치(패치노트 번역본과 같음). 덫에 대한 실제 반복 발동은 여전히 미검증 | 쉐도우 현행판 CQ1 |
| F030 | Duplicity·Eclipse·Nightmare 툴팁(Glory 100 요구 등), Eclipse는 4초 후 어둠이 초당 6, 매초 40%씩 가속 소모 | S6(ExileCon 방송·LumdouN) | 툴팁 | Eclipse 영광 100은 S2와 일치(독립성 낮음) | 어쌔신 계열 |
| F031 | 빙결 소모(페이오프) 스킬을 빙결이 풀리기 전 3번까지 쓸 수 있다 | S7 | 평가(원문 요약) | **부분 일치**: 원문은 일반·마법 1회, 레어 2회, 유니크 3회. 3회는 유니크 기준 | 석궁 후보, 쉐도우 동결의 덫 |
| F032 | 위치헌터 Sorcery Ward 보호막 최대치 32,000 → 5,000. 대부분 빌드가 1~1.5만이었으므로 큰 하향 | S7 | 평가 | 수치는 원문 일치(5,000, 이전 32,000). 영향 평가는 Fubgun 의견 | **Claude 석궁 위치헌터 후보 방어** |
| F033 | 트리의 최대 충전 출처가 사라지고 +2 노트블만 +1로 남음 → 충전 소모형 빌드 큰 하향 | S7 | 평가 | 원문 일치 | 듀얼리스트(Echoing Strikes 잔상 = 격분 충전 수) |
| F034 | 이동 내장 공격의 이동 거리가 스킬 사용 속도에 비례해 줄어 공격 이동 운용이 하향 | S7 | 평가 | 원문 일치(일부 근접 공격은 이미 그렇게 동작) | 돌진형 스킬(Rending Dash, 맹독 타격) 체감 |
| F035 | 치명타는 무기·투구·장갑·목걸이 외 출처가 사실상 사라짐 | S7 | 평가 | 트리 치명타 제거는 원문 일치. 아이템 범위 진술은 미검증 | 치명타 의존 설계 전반 |
| F036 | 인필트레이터가 "매우 좋아 보인다" | S7 | 평가 | 근거 설명 없음 | 쉐도우 현행판(인필트레이터) |
| F037 | 검 스킬 16종 티어: I 피 묻은 칼날·교전·충전 베기·모래 휩쓸기 / III 대지 분리·실혈(Haemorrhage)·위협 / V 칼날 내리꽂기·찢는 질주(Rending Dash)·천공(Perforate) / VII 회오리바람 / IX 메아리치는 타격·칼날 도관·피의 격노 / XI 세계절단자 / XIII 강철 비 | S8 | 툴팁 | 위키 Sword 표와 대체로 일치. 위키의 Slicing Winds 대신 S8은 피의 격노(Blood Rage)를 IX에 둠. **회오리 7티어 재확인 → Claude 듀얼리스트 후보 '13티어' 기재 오류 확정(2출처)** | 듀얼리스트 기사 후보 CQ7 |
| F038 | 회오리바람은 쌍수 또는 양손만 가능(한손+방패 불가). 양손 전용은 칼날 내리꽂기·세계절단자 둘뿐 | S8 | 툴팁 | 미검증 | 듀얼리스트 무기 선택 |
| F039 | 핏빛 태세 진입은 초반엔 패링 → 피 묻은 칼날 누르고 있기(준비 태세) → 핏빛 태세뿐, 이후 격분 충전 소모로도 진입. 모래 태세는 기절 준비 상태 적을 모래 휩쓸기로 치면 진입 | S8 | 관찰 | 미검증 | **듀얼리스트 기사 후보 루프(피의 태세 회오리) 진입 비용** |
| F040 | 회오리바람 13레벨: 공격 속도 330%, 공격 피해 55%. 핏빛 태세 시 피의 파장 3.1초마다 5개, 모래 태세 시 모래 원반 0.15초마다. 바람 속성으로 원소 지대 흡수 | S8 | 툴팁 | 위키 기재(피의 파동 출혈 부여, 강화 8초)와 표현 차이. 미검증 | 듀얼리스트 기사 후보 |
| F041 | 실혈(Haemorrhage) 13레벨 피해 73%: 세 번 긴 베기, 준비 태세면 즉시, 출혈 걸린 적의 출혈 피해를 더 빨리 받게 함, 최후 타격 범위 증가. 체험자 본인은 미사용 | S8 | 툴팁 | 위키 '물리 명중 피해의 200% 출혈 파열'과 수치 표기 다름(같은 효과의 다른 서술일 가능성) | 듀얼리스트 기사 후보 보스 마무리 |
| F042 | 찢는 질주(Rending Dash) 13레벨: 피해 141%, 재사용 4.5초, 바람 칼날 즉시 활성, 혈액 상실 적 추가 생명력 상실, 태세 유지 | S8 | 툴팁 | F022(S5)와 일치 | 듀얼리스트 기사 후보 |
| F043 | 피의 격노(Blood Rage): 버프, 재사용 8.70초, 모든 격노 소모, 격노 1당 5% 초과 확률로 격분 충전, 격노 20당 격분 충전 1 | S8 | 툴팁 | 미검증 | 격분 충전 수급(트리 충전 축소 F033과 함께 볼 것) |
| F044 | 메아리치는 타격 13레벨: 재사용 10.40초, 시전 0.80초, 잔상 2개 + 격분 충전 1당 1개 | S8 | 툴팁 | F018(S5)·F014(S1)와 일치. 재사용은 12.8(레벨 1?)과 10.4(13레벨) 차이 | 듀얼리스트 |
| F045 | 교전(Engage): 패리 후 사용 시 격분 충전 1 획득 / 피 묻은 칼날: 패리 후 명중 시 출혈, 누르고 있으면 준비 태세 | S8 | 툴팁 | Claude 후보에 '교전 위키 본문 신뢰 특히 낮음'으로 적었던 부분을 대체할 자료 | 듀얼리스트 기사 후보 보조 |
| F046 | 패리는 버클러를 요구한다(Parry: Requires Buckler). 1.0에서 레벨 스케일·방패 방어도/회피 기반 추가 피해로 변경 | S6 | 툴팁(0.5.5) + 원문(1.0 변경) | 원문 일치(변경분). 버클러 요구는 0.5.5 툴팁 | **듀얼리스트: 패리 경유 핏빛 태세 ↔ 회오리(쌍검·양손) 무기 충돌** |
| F047 | 기사 노드 목록: Glory Generation ×2(영광 스킬 2초당 영광 1), Lead the Crusade(2초당 영광 3 + 택1), Honourbound(영광 10 소모당 용맹 4), Oathsworn, Bannerlord(깃발 5종 택1), Esteemed Mentor, Righteous Bastion, Glorious Entrance(Liberator's Chariot), 작은 노드(동료 피해, 방어도·회피, 깃발 지속, 강화 공격 피해, 막기) | S6 | 툴팁·원문 | 노트블은 원문 일치. 작은 노드·연결 구조는 미검증(일부 레딧·중국어 번역 출처) | 듀얼리스트 현행판 영광 엔진 |
| F048 | 모래 휩쓸기 20레벨: 실명, 기절 준비 적 강력 기절, 격분 충전 소모 시 모래 원반, 강력 기절 또는 격분 소모 시 모래 태세, 다른 스킬 사용 중 끼워 쓰기 가능, 쌍수 35% 감폭 | S6 | 툴팁 | S8과 일치(실명은 S8 개요 부제에만 있고 상세엔 없음) | 듀얼리스트 현행판 |
| F049 | 인필트레이터 The Grand Heist는 **셋 중 하나만 선택**: Maligaro's Perfection(아이템, 명중 시 궤뚫기 추출 +1, Maligaro's Extraction 스킬) / Izaro's Prototype / Cadigan's Masterwork | S6(공식 공개 툴팁 "Select one option to allocate"), S9 | 툴팁 | 미검증. S9는 Perfection을 4차 후보로 택함 | **쉐도우 현행판 CQ16** |
| F050 | Lord's Labyrinth의 Dart Traps: 18레벨, 재사용 0.4초 5회, 공격 피해 120%, 명중 시 중독 + **불구(Maim)**, 투사체 4발 원형 | S6, S9 | 툴팁 | S9와 일치. 툴팁에 궤뚫기 추출 문구 없음 — S9의 "다트가 명중마다 궤뚫기 추출" 진술은 **툴팁과 불일치, 검증 필요**. 쉐도우 현행판의 '힘줄 절단'은 오기 | 쉐도우 현행판 보스 엔진 |
| F051 | 뇌진탕 덫 20레벨: Payoff·Hazard 태그, 재사용 6초 3회, 충격파 290%(기절 500% 증폭), 빙결된 대상 명중 시 Icy Blast 1363%(냉기 전환), 점화 대상은 점화 지대, 가스 구름 범위 50% 증폭 | S6, S9(13레벨대 1,300%로 낭독) | 툴팁 | 일치 | 쉐도우 현행판 CQ17 |
| F052 | 빙결 소모 스킬을 3번(트리 노드로 4번)까지 쓸 수 있다 | S9 | 평가(원문 요약) | **부분 일치**: 원문은 일반·마법 1회, 레어 2회, 유니크 3회(F031과 같음). 트리 +1 노드는 확인 불가 | 쉐도우 현행판 CQ17 |
| F053 | Detonate: 은신 중 사용 시 모든 기폭이 매복 취급, 어둠으로 피해 증가. 기폭된 덫 범위 26% 증폭 | S6(출처 ExileCon 2026 Day 2), S9 | 툴팁 | 일치. S9의 "어둠 1당 2% 증폭, Shroud 1회당 어둠 10"은 확인 불가 | 쉐도우 맵핑·보스 보조 |
| F054 | Shroud는 돌진형 은신 스킬이고 처치 시 초기화되며 사용 시 덫 재사용을 초기화한다 | S9 | 관찰(공개 영상 기반 진술) | **해소(2026-12-11):** 사용자 제공 캡처 S4-01 「연막」(젬 13레벨, 한국어 툴팁)이 돌진·은신형을 보여 줌 — 공격, 단검 필요, 재사용 대기 7.40초, 기절 축적 300% 증폭, 2.5m 실명, 고유 몬스터 8m 실명, "은신 중이 아닐 때 적 처치 시 재사용 대기 초기화", 망령 생명력 788. vaal.tools 1.0 단검 페이지(20레벨: 재사용 7.00초, 94%, 출처 표기 Official release page)와 일치. S6의 "스피릿 25 지속형"은 vaal.tools /skills/shroud/의 0.5.5 구 젬(다른 스킬) 문구로 판단. 덫 재사용 초기화 진술(S9)은 캡처에 없음 → 그 부분만 확인 불가 | 쉐도우 맵핑 |
| F055 | Cluster Trap: 투사체 15발의 산개 거리는 범위 증가로 늘지 않아 범위를 키우면 겹친다 | S9 | 관찰(공개 영상 기반 추정) | 미검증. 툴팁(F026)에는 "투사체 수 변경 불가"만 기재 | 쉐도우 현행판 궤뚫기 부여원 |
| F056 | 동결의 덫 20레벨: 명중 시 궤뚫기 1회 추가 추출, 궤뚫기 추출 시 얼음 파편 발동, 재사용 6초 2회, 1차 폭발 217% | S6 | 툴팁 | S9의 "최대 16회 추출" 진술은 툴팁 문구와 다름(검증 필요) | 쉐도우 현행판 보스 엔진 |
| F057 | Galvanic Rounds(구 Shockburst Rounds): 5티어(이전 11), 감전 확률 400% 증폭, 공격 피해 30~190%(1~20레벨), 연쇄 번개 광선(투사체와 같은 피해, 2회 연쇄) | S10 | 원문 요약 | 원문 일치(패치노트) | 석궁 위치헌터 후보 |
| F058 | 석궁 탄약 스킬은 다른 탄약 스킬을 쓰는 동안 뒤에서 재장전되고, 비용은 재장전이 아니라 사용 시 지불 | S10 | 원문 요약 | 원문 일치 | 석궁 위치헌터 후보 |
| F059 | 유탄은 석궁에서 발사되는 유탄 1발마다 재사용 1회를 소모하고, 추가 유탄은 연속 발사로 나간다 | S10 | 원문 요약 | 원문 일치 | 석궁 |
| F060 | Armour Explosion 보조: 방어도를 완전히 깨면 폭발, 공격 피해 75~365%(1~20레벨, 부모 젬 레벨 복사), 반경 1.6m | S10 | 원문 요약 | 원문 일치 | 듀얼리스트(참고) |
| F061 | Earthquake는 기존 들쭉날쭉한 지면(Jagged Ground) 위에도 새로 만들 수 있다. Boneshatter는 기절시킨 적 등급에 따라 인내 충전 1/2/3 획득. Shockwave Totem 마나 비용 70% 감소 | S10 | 원문 요약 | 원문 일치 | 참고(토템 지대 파동 구조) |
| F062 | 명중을 가정하는 보조 젬은 '명중하지 않는 공격'(Hollow Form, 덫 던지기)을 더 이상 보조하지 않는다. 덫이 발동하는 스킬에는 가능한 경우 계속 적용 | 패치노트(S10 대조 중 확인) | 원문 | 원문 기재. 영상에는 없음 | **쉐도우 현행판 보조 젬 선택(CQ3 관련)** |
| F063 | 화염 덫은 기폭 장치이며 가스 구름을 터뜨리는 대체 수단(점화된 적이 구름을 터뜨리지 않게 된 변경의 대안) | S10 | 관찰 + 원문 | 기폭 장치 태그는 S4 툴팁과 일치. 점화 변경은 원문 일치(F 기존 항목) | 쉐도우 맵핑 엔진 |
| F066 | **검을 쌍수로 장비하면 흘려보내기(패링)를 할 수 있다.** 핏빛 태세를 쓰려면 쌍수로 전환해야 한다. 이어서 피 묻은 칼날을 쓰면 핏빛 태세 | S13 | 원문(공식 시연 발언) | **F046과 충돌**: 패리 버클러 요구는 0.5.5 툴팁이며, 1.0에서 쌍수 검은 패링을 부여하는 것으로 보임. 출시판 확인 필요 | **듀얼리스트: 쌍검 한 세트로 패링 → 핏빛 태세 → 회오리 가능(현행판 근거 붕괴)** |
| F067 | 방패로 바꿔 들면 준비 태세에서 곧바로 적을 후려칠 수 있다(적의 공격을 기다리지 않는 흘려보내기) | S13 | 원문(공식 시연 발언) | 미검증 | 듀얼리스트 무기 세트 운용 |
| F068 | 두 번째 무기 세트로 '흘려보내기를 부여하는 한손 검 + 타지'를 쓰고, 룬벼림 타지는 **태세를 유지하는 특수 흘려보내기**를 준다. 핏빛 태세에서 써도 유지. 이후 회오리바람으로 학살(회오리는 쌍수·양손 전용이므로 세트를 다시 바꿨을 것) | S13 | 원문(공식 시연 발언) + Claude 추론 | 세트 교체 후 태세 유지를 **간접 시사**(추론). 화면 미확인 | CQ14 |
| F069 | 흘려보내기 디버프 지속시간을 늘리는 신규 검 기본 유형, 신규 패시브, 흘려보내기로 방어구 파괴 보조 젬이 있다 | S13 | 원문(공식 시연 발언) | 미검증(이름 미공개) | 듀얼리스트 |
| F070 | 회오리바람은 폭풍(바람)으로 간주되어 원소 지면을 흡수. 칼날 내리꽂기 핏빛 강화의 피 웅덩이를 지나도 회오리에 피가 묻는다. 피·모래·얼음·화염·번개를 동시에 묻힐 수 있다 | S13 | 원문(공식 시연 발언) | S8과 일치 | 듀얼리스트 맵핑 |
| F071 | 개발진 엔드게임 예시 ①: 대지 분리 + 카옴의 광기 혈통 보조, 칼날 도관(+우주의 영사기 보조로 원거리), '전투 격분'으로 격분 충전 → 모래 휩쓸기로 모래 태세 → 칼날 내리꽂기 모래 폭풍. 신규 보조 '모래 폭풍'(모래 원반에 번개), 매장된 칼날 근처 명중 시 격노가 쌓이는 신규 주요 패시브, 검 소나기로 매장된 칼날을 까는 스킬(자막 '강철의 지배' — 강철 비로 추정) | S13 | 원문(공식 시연) / 평가(조합) | 미검증. 조합 자체는 '평가'로 취급 | 듀얼리스트 모래 축 |
| F072 | 개발진 엔드게임 예시 ②: 고유 검 '오로의 희생'(화염 피해, 신규 스킬 지옥불 걸음, 희생의 불길 최대 시 격분 충전) → 피 묻은 칼날로 핏빛 태세 → 회오리바람. 출혈을 화염 피해 기반으로 바꾸는 고유 반지, 원소 지대용 고유 아이템. 메아리치는 타격으로 격분 소모 | S13 | 원문(공식 시연) / 평가(조합) | 미검증 | 듀얼리스트 핏빛 축 |
| F073 | 시연 빌드들은 전직을 하나도 쓰지 않은 상태 | S13 | 원문 | — | 체험·시연 성능 평가 보정 |
| F074 | 마스터 앳 암즈 노드: Formative Years(택1: Blades of the Blackguard / Blood of the Arena / Sand of the Dunes), Defensive Styles(택1), Manifold Master, Lessons in War(택1: 던지는 무기 3종 + 각 강화 4개), Traditions of Combat(택1: Vaal / Maraketh / Karui Artefacts) | S15·S16 | 툴팁(공식 공개 이미지 전사) | 원본 이미지(S16) 판독 일치. 노드 경로·포인트 수 미확인 | 듀얼리스트 전직 선택 |
| F075 | **Blood of the Arena: 물리 명중이 '혈액 상실(Blood Loss)'을 유발**(물리 피해의 20%), 처치 시 혈액 상실의 32% 흡수, 소모된 혈액 상실의 18% 흡수 | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. **S10의 "모든 물리 명중이 출혈 → 피 묻은 칼날이 항상 핏빛 태세" 해석과 다름.** 툴팁은 출혈(Bleeding)이 아니라 혈액 상실. 피 묻은 칼날의 핏빛 진입 조건은 "출혈을 걸었을 때"이므로 이것만으로 패링 생략은 **불확실** | 듀얼리스트 핏빛 축, 찢는 질주(혈액 상실 70% 소모)와 연계 |
| F076 | Defensive Styles ③: 최근 막지 않았으면 다음 명중을 자동으로 흘려 막음(Deflect), 막으면 격분 충전 1(최근 막지 않았을 때) | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. 'recently' 기준(통상 4초)은 S14 진술. 미검증 | **듀얼리스트 핏빛 진입: 격분 충전 → 피 묻은 칼날 출혈 폭발 → 핏빛 태세(패링 없이)** |
| F077 | Manifold Master: 무기 세트 1개 추가(총 3), 세트마다 무료 무기 숙련 1개, 무기 속성 요구 20% 감소, 패시브 6점이 무기 세트 포인트로 | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. — | 듀얼리스트 다중 세트 |
| F078 | 무기 숙련: Conviction(혈액 상실 20% 처치 흡수, 물리 피해 행운, **최후 타격 2회 연속**), Determination(존재 범위 처치 시 위협, 패리 디버프 +1초, 타격 6초마다 흡혈 강화), Pinpoint(점화 지속 20%, 재사용 회복 20%, 이동 중 스킬 감속 20% 감폭), Ruin(타격 범위 피해, 처치 시 영광 1, 함성이 공격 1회 추가 강화), Malice, Consideration, Bombardment | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. — | 듀얼리스트(천공 드릴·실혈 최후 타격 2회) |
| F079 | Lessons in War 던지는 무기: Conduit(타격·투사체로 번개), Forge(타격 시 화염 섬광, 강타 시 용암), Tempest(투사체 복사·강타 시 얼음). 던진 무기는 회수 전까지 공격 불가 | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. — | 다중 세트 전제 |
| F080 | Traditions: Vaal(공격 명중 시 출혈 악화 10%, 무기 속성 요구 30% 감소, 화염 피해로도 생명력 흡수), Maraketh(냉기가 인화성·점화에 기여, 모래 원반이 바람 칼날 1, 힘 15%), Karui(최대 생명력 +200, 생명력 비용의 15% 물리 피해, 마나 플라스크로 보호막) | S15·S16 | 툴팁 | 원본 이미지(S16) 판독 일치. — | 듀얼리스트 |
| F081 | P4wnyhof 평가: 마스터 앳 암즈가 기사보다 모든 면에서 낫다. 본인 계획은 피 묻은 칼날 → 실혈·천공 → 회오리·메아리치는 타격 → 세트 2 세계절단자 | S14 | 평가 | — | — |
| F082 | 무기 숙련 7종은 모두 '포인트 없이 찍을 수 있는 패시브'. Lessons in War 하위 노드 자리 4개는 던지는 무기 선택에 따라 효과가 바뀌는 공용 자리로 보임. Formative Years·Traditions·Defensive Styles는 트리 중앙에 인접 | S16 | 툴팁(숙련 무료) / 이미지 판독·추정(구조) | 숙련 무료는 원본 문구. 구조는 해상도 한계로 추정 | 듀얼리스트 현행판 전직 순서, CQ22 |
| F083 | Izaro의 프로토타입: 기계 토템이 활성화된 동안 오라로 **위해 요소(덫 포함)가 정상적으로 기폭되지 않게 하고**, 대신 주기적으로 충격파를 방출해 범위 안의 **모든 위해 요소를 반복적으로 기폭**한다 | S17 | 원문(공식 시연 발언) | 툴팁(F029·S15)과 일치. "반복 기폭"을 개발사가 직접 설명. 반복 횟수 상한·덫 지속시간·재기폭 피해 크기는 미확인 | **쉐도우 현행판 CQ1 — 부분 해결(반복 기폭은 공식 설명)** |
| F084 | 공식 엔드게임 시연: Izaro 토템을 놓고 덫을 최대한 많이 던짐 → 모든 덫이 동시다발적으로 터지며 화살침(Lord's Labyrinth) 난사, 몬스터는 검은 독액(Maligaro's Workshop)에 꿰뚫림, 칼구르 스킬 '전도성 룬'으로 위해 요소 추가, '창의 지대'도 섞음 | S17 | 원문(공식 시연) / 평가(조합) | 한 빌드에 Grand Heist(Izaro) + Target 3종(Workshop·Labyrinth·Cadigan's Forge)을 함께 쓴 것으로 보임 → Target 노드끼리 배타적이지 않을 **가능성**(포인트 수는 미확인) | 쉐도우 현행판 CQ2 |
| F085 | '전문적인 계획(Expert Planning)'은 재사용 대기시간이 있는 모든 스킬에 추가 횟수 → 덫·은신 스킬, 함성 '저주받은 자의 속삭임'에도 적용 | S17 | 원문(공식 시연 발언) | 툴팁과 일치 | 쉐도우 |
| F086 | (반박 대상) 일부 공략 사이트(mmopixel)는 "토템이 덫을 기폭하지 않는다"고 기재 | 웹 기사 | 평가 | **F083(공식 시연)과 충돌 → 오류로 판단** | — |
| F087 | 스킬 젬에는 **직업 제한이 없고 무기 조건(과 속성 요구)만 있다.** 예외는 전직 노드가 주는 스킬(Blood of the Arena, Izaro's Prototype 등)과 고유 아이템이 주는 스킬 | 대곤님(플레이 경험), S18 | 전언 / 관찰 | S18 데이터 구조에 직업 필드 없음. 요구 조건은 레벨·속성·무기뿐이고, 전직 부여(ascGrants)·고유 부여(uniqueGrants)는 따로 표시됨. 1.0 패치노트에 직업 제한을 새로 두는 문구 없음(원문 검색). 1.0에서도 유지되는지는 추정 | 모든 빌드의 후보 범위 |
| F088 | Blood Hunt(창, 7티어, 23레벨, 덱스): 혈액 상실을 겪은 적을 치면 피의 폭발(공격 피해 100~487%) + 소모한 혈액 상실의 25%만큼 생명력 손실, 소모량에 따라 범위 최대 500% 증가. **출혈을 소모**하고 출혈은 걸 수 없음. 1.0 변경은 추가 공격 시간 표기뿐 | S18 | 툴팁(0.5.5) + 원문(1.0 패치노트 문구) | 미검증 | 듀얼리스트 타 무기 재탐색 |
| F089 | 실혈(Haemorrhage) 20레벨: 출혈 중인 적을 치면 물리 명중 피해의 200%(최후 타격 400%)만큼 출혈을 파열 = 출혈 피해를 더 빨리 줌(소모 문구 없음). 쌍수 시 20% 감소, 출혈 대상 명중 시 폭발(250%) | S6(vaal.tools 1.0 공개 자료) | 툴팁 | F041의 "200%"와 일치. 출시판 수치 미검증 | 듀얼리스트 보스 루프, F088과의 충돌 판단 |
| F090 | 창 출혈 스킬: Rake는 1.0에서 "출혈 강도 100% 증폭"이 삭제됨. Rapid Assault는 6연타 마지막에 출혈 + 불구, 박힌 창촉은 기폭 스킬로 터짐 | S18 | 툴팁 + 원문(1.0 패치노트) | 미검증 | 듀얼리스트 타 무기 재탐색 |
| F091 | Shroud: **단검 필요**한 짧은 돌진 + 은신, 은신 중 다음 공격은 매복. 보조 젬으로 사용마다 어둠 10, 어둠 1당 2% 증폭(첫 명중 20%). 처치 시 초기화. 활 빌드가 무기 세트 2에 단검을 두고 사용 | S19 | 전언 | 돌진·은신·단검 필요·처치 시 초기화는 **S4-01 캡처로 확인**(F054 참조). 어둠 10·어둠당 2%(보조 젬 경유) 진술은 캡처에 없음 — 단, 어쌔신 전직 문구(Darkness: 매복 시 어둠 1당 2% 증폭)와는 일치. 보조 젬 부분은 확인 불가 | 쉐도우 맵핑, 듀얼리스트 세트 3 후보 검토 |
| F092 | 무기 세트 패시브: 트리 포인트 일부를 세트 1 / 세트 2 전용으로 지정할 수 있고, 각 스킬도 어느 세트에서 쓸지 지정한다(표식은 세트 2, 주력은 세트 1 식으로 배분) | S19 | 관찰(0.x 게임 내 기능 설명) | 0.x 기존 기능. 마스터 앳 암즈 세트 3·세트 포인트 6점(F077)과의 관계는 미확인 | 듀얼리스트 CQ15, CQ22 |
| F093 | 젬 티어별 요구 레벨(0.5.5 데이터): I 1 · III 7 · IV 11 · V 15 · VII 23 · VIII 27 · IX 32 · XI 42 · XIV 59. 정신력 스킬 Herald of Blood·Attrition·Wind Dancer 11레벨(30), Time of Need 27레벨(30), Bloodhound's Mark 32레벨 | S18 | 툴팁(0.5.5) | **F017(위키: 회오리 VII 22, 세계절단자 XI 41)과 1 차이.** 1.0 레벨은 출시 후 확인 | 듀얼리스트 레벨링 기준점 |
| F094 | 한손검 베이스(0.5.5 추출, 드롭 레벨/기본 DPS): Shortsword 1/11.6, Broadsword 6/16.8, Vampiric Blade 11/23.2, Scimitar 16/28.7, Charred Shortsword 21/42.4, Sickle Sword 28/42.0, Falchion 33/48.0, Treasured Blade 40/55.8, Messer 52/68.8, Dark Blade 65/83.7. 1.0 미리보기: Cutlass 45(61.5, 내재 "준비 태세 이동 감속 25% 감소"), Kopis 51(60.2, 치명 8%), Runic Shortsword 약 60(소켓 +1), Commander Sword(Rally) | S20 | 툴팁(0.5.5 추출) / 관찰(1.0 스크린샷) | 사이트가 "바뀔 가능성 높음"으로 표시. 미검증 | 듀얼리스트 무기 투자 기준점 |
| F095 | (사용자 플레이 경험) 공성 폭포(Siege Cascade)처럼 탄을 쏘아 올려 바닥에 깔고 터뜨리는 방식은 답답하다. 공격 속도·투사체 속도가 빨라야 한다. 사격 중 이동 속도가 느려진다. 피해가 모자라면 몹에게 몰린다. 보스가 움직이는 동안은 피해를 넣기 어렵고, 보스가 멈췄을 때 폭딜이 들어가야 한다 | 대곤님(채팅, 2026-12-10) | 전언(직접 플레이) | 0.x 플레이 기준. Stormblast는 직접 써 본 것이 아니라 Siege Cascade와 비슷한 방식이라는 판단 | 석궁 재설계 요구 조건 |
| F096 | Stormblast Bolts 1.0: 아크 공격(예: Galvanic Rounds 연쇄)에 맞아도 기폭, 폭발 267~632%(9~20레벨), Detonator 기폭 시 30% 증폭, 11티어. 0.5.5 툴팁: 목표 지점 **주변에 착지**, 한 클립 5발, 이동 중 사용 가능 | 패치노트 원문, S18 | 원문 / 툴팁(0.5.5) | 원문 일치. "chained to from Galvanic Rounds" 문구는 볼트가 연쇄 대상이 된다는 뜻일 **가능성** → CQ9 부분 답 | 석궁 보스 폭딜 |
| F097 | 이동 중 스킬 사용 감속 감소: Pathfinder Running Assault 40% 감소(1.0, 이전 30%), 마스터 앳 암즈 Pinpoint 숙련 20% 감소(F078). 둘 다 직업 무관 무기에 적용되는지는 문구상 제한 없음 | 패치노트 원문, S15·S16 | 원문 / 툴팁 | 미검증 | 석궁 이동 감속 대책 |
| F098 | 석궁 탄약 투사체 속도(0.5.5, m/s): Galvanic Shards 50, High Velocity Rounds 42, Fragmentation Rounds 40, Shockburst Rounds(1.0 Galvanic Rounds) 35(공격 속도 400%), Incendiary Shot 34.2, Armour Piercing Rounds 32.5(공격 속도 425%), Permafrost Bolts 28, Explosive Shot 23.4(공격 속도 70%). 석궁 계열 Detonator 태그: Explosive Shot, Explosive Grenade | S18 | 툴팁(0.5.5) | 1.0 이름 변경: Shockburst Rounds ↔ Galvanic 계열 이름 교환(원문). 수치 미검증 | 석궁 재설계 |
| F099 | 방어구 파괴 1.0: **효과는 상향** — 완전 파괴 시 받는 물리 피해 25% 증가(이전 20%), 방어구 파괴·완전 파괴 기본 지속 15초(이전 12초), Riven·Sundered Armour가 완전 파괴 지속을 갱신하고 그 지속을 물려받음(이전 6초 등으로 만료), High Velocity Rounds의 Riven Armour 15초·갱신. **공급원은 하향** — 패시브 트리의 방어구 파괴 공급원 삭제, Armour Break I~III 보조 젬 획득 불가, Mark for Death는 "받는 방어구 파괴 30~40% 증가"로 변경, Rolling Slam·Wind Blast·Skeletal Reaver 파괴량 감소 | 패치노트 원문, 대곤님("방어구 파괴 버프") | 원문 / 전언 | 원문 일치. 사용자 진술은 효과 쪽과 일치, 공급원 감소는 별도 | 석궁 물리 축(Armour Piercing Rounds → High Velocity Rounds) |
| F100 | 석궁 재장전: 탄약 스킬은 다른 탄약을 쓰는 동안 뒤에서 재장전(F058) → **탄약을 바꾸는 즉시 발사 가능**. 별도로, 석궁의 재장전 속도 증가 옵션이 두 배로 적용되던 버그 수정(체감 하향). 베이스별 재장전 시간 변경(예: Dyad 1.1→0.8초, Bleak·Desolate 0.8→1.0초, Runemastered Dyad 0.75→0.5초) | 패치노트 원문, 대곤님 | 원문 / 전언 | 원문 일치 | 석궁 탄약 교대 운용 |
| F101 | (Knight) Oathsworn의 성소 버프는 한 번에 하나만 유지되어 여러 성소를 쌓을 수 없다 | S21 | 전언 | 공식 문구("random non-damaging Shrine buff for 20 seconds")에는 중첩 여부가 없음. 미검증 | 기사 후보 평가 |
| F102 | (Knight) 기수(Banner) 노드로 즉시 핏빛 태세에 들어갈 수 있다(캠페인에서 유용) | S21 | 전언 | 공식 문구에 태세 관련 문장 없음. 어떤 노드·기수인지 불명확. 미검증 | 기사 후보 평가 |
| F103 | (평가) S21 티어: S = Tactician, Infiltrator(덫, 작성자 본인 리그 스타터), Acolyte of Chayula, Martial Artist, Gemling / A = Titan, Deadeye, Pathfinder, Amazon, Spirit Walker, Warbringer, Oracle, Lich, Infernalist / B = Stormweaver, Shaman, Disciple of Varashta / C = **Knight**("Chariot은 영상에서 쓸모없어 보였다", 검 빌드는 Titan·Pathfinder가 낫다, Squire만 기대), Invoker, Smith of Kitava, Witchhunter(보호막 상한 32,000→5,000), Chronomancer. Assassin·Master at Arms는 정보 부족으로 제외("Master at Arms는 굉장해 보인다") | S21 | 평가 | 해석. 빌드 골자 변경 근거로 쓰지 않음(프로젝트 지침 §3.3) | 참고 기록 |
| F104 | 1.0 토템·대리 사용 규칙: "The costs of skills used by Totems now must be spent by the player each time they are used." / "Objects which use your skills for you, such as totems, use the cooldowns from your skill when they use them, rather than having their own independent cooldowns for using your skill. These objects can also consume your charges or infusions for those skills." | 패치노트 원문(Skill Changes) | 원문 | 원문 일치. **Izaro's Prototype에 적용되는지는 미확인**: Izaro 토템은 덫 스킬을 대신 "사용"하지 않고 설치된 위험 지대를 파동으로 기폭·재무장하며, 파동 주기가 따로 있다(2초, 재사용 회복 배율 적용). 재무장이 덫 스킬의 사용 횟수·재사용 대기·비용을 소모하는지가 갈림 → CQ26. 대곤님 지적(2026-12-11)으로 쉐도우 엔진과 연결 | 쉐도우 보스 엔진 |
| F105 | Acolyte of Chayula 1.0의 새 전직 노드("Unravelling"로 들림)로 **혼돈 피해가 빙결을 걸 수 있다** → 혼돈 Null Trap이 빙결을 대신하고 뇌진탕 덫 Icy Blast로 이어짐(맵핑 1버튼, 보스 2버튼) | S22 | 전언 → **원문 확인** | 1.0 패치노트 원문: "The Unravelling Ascendancy Passive Skill now requires Waking Dream, and is now a multi-choice Passive with 4 options" — 선택지 중 "Chaos Damage from Hits also Contributes to Freeze Buildup"(vaal.tools 1.0 페이지). Waking Dream = Into the Breach(Chayula 불꽃 생성), Choice of Power = 보라 불꽃만 생성·잔해 효과 50%·수집 거리 50%. 보라 불꽃 1중첩 = 피해의 7%를 추가 혼돈으로, 최대 10중첩(0.5.5 툴팁) | 덫 축의 전직 대안(직업 무관) |
| F106 | Scrap Collector(정신력 스킬): 덫이 고철 잔해를 떨어뜨리고, 4개를 주우면 다음 덫이 재사용 대기 없이 나감. 연막 사용 시 덫 재사용 대기 초기화 | S22 | 전언 | Scrap Collector는 사전 체험 수치만 있음(독립 설계 F40). 연막의 덫 초기화는 S9와 같은 주장이나 사용자 캡처 S4-01 툴팁에는 없음(F054) — 같은 진술이 두 작성자에게서 나왔을 뿐 독립 확인 아님 | 쉐도우 덫 재사용 |
| F107 | 트리(사전 공개판 기준) 주장: 1점 노드 "Heavy Frost" = 빙결된 대상의 냉기 저항 무시 / 빙결 소모 +1 노드 / 혼돈 적중에 Wither를 다시 걸게 하는 키스톤(Withering Disintegration으로 들림). 1.0에서 Wither는 지속 피해에만 적용으로 변경 | S22 | 전언 | 키스톤은 **패치노트 원문으로 확인**: "Withering Disintegration … Witch/Sorceress 시작 위치 북동쪽 … Withered you inflict also increased Chaos Hit Damage Taken, and You deal no Damage over Time". Withered 자체는 1.0에서 "받는 지속 피해 5% 증가, 최대 10회"(원문). Heavy Frost·빙결 소모 +1 노드는 트리 미공개로 확인 불가 | 쉐도우 덫 보스 피해 |
| F108 | 노출(Exposure) 1.0: "Exposure now applies -30% to Elemental Resistances if not otherwise specified (previously -20%)." / Cold Exposure 보조 젬: "inflict Exposure for 8 seconds on inflicting Freeze (previously on Critical Hit with Cold Damage)" / Potent Exposure: 노출 효과 30% 증가(이전 20%) / Shattering Concoction 품질: 노출 효과 30% 증가. Frost Bomb은 자체 수치(처음 20% + 파동당 2%, 최대 50%)를 명시하므로 이 기본값 변경 대상이 아닐 가능성(추정) | 패치노트 원문 + vaal.tools Frost Bomb(0.5.5) | 원문 | 원문 일치. 대곤님 질문(2026-12-11)으로 대조. 서로 다른 노출(Cold Exposure의 냉기 노출과 Frost Bomb의 원소 노출)·저주(Elemental Weakness)가 함께 적용되는지는 미확인 | 쉐도우 딜 증폭(버튼 없는 저항 감소) |
| F109 | 보조 젬은 더 이상 공격이 명중한다고 가정하지 않는다. **덫을 던지는 동작**처럼 명중하지 않는 공격은 많은 보조 젬의 지원을 받지 못하고, 가능하면 덫이 발동시키는 스킬을 지원한다 | 패치노트 원문(Support Gem Changes 첫머리) | 원문 | 덫 보조 젬을 고를 때 "던지기"가 아니라 "폭발 명중"에 붙는지 확인 필요 | 쉐도우 보조 젬 |
| F110 | Ice Bite I: 직접 쓰거나 **직접 발동시킨** 스킬도 지원, 지원 스킬로 빙결시키면 6초 동안 피해의 25%를 냉기로 추가(유니크를 얼리면 버프 지속 50% 더 김). Ice Bite II도 발동 스킬 지원·유니크 50% 규칙 | 패치노트 원문 | 원문 | 버튼 없는 추가 피해. 덫 폭발이 "직접 발동"으로 인정되는지 검증 필요 | 쉐도우 딜 증폭 |
| F111 | Elemental Armament III → **Elemental Conflux**: 원소 공격 피해 20% 증폭, 원소 이상 부여 불가, 명중 대상의 원소 이상 1개당 공격 피해 5% 증폭 | 패치노트 원문 | 원문 | 빙결을 동결의 덫이 맡으면 뇌진탕 덫에 붙일 수 있는 별도 증폭(more) 후보 | 쉐도우 딜 증폭 |
| F112 | 기타 원문: Overwhelming Presence(정신력) 존재감 범위 적의 원소 이상 임계치 18~24% 감소(less) / Cooldown Recovery I 30%·II 40% / Rearm I 1티어·25%, II 35%(Surpassing) / Biting Frost I·II의 "빙결된 유니크에 20% 증폭" 삭제 / Delayed Reaction: 지속 없는 위험 지대에 기본 2초 / Frostfire는 빙결 소모 횟수를 전부 써서 점화 강화(빙결 소모형 빌드와 충돌) / 재사용 대기는 효과가 시작될 때 시작, 재사용 대기 우회 시 대기 재시작 / 쉐도우·몽크 구역에 신규 패시브 166개 | 패치노트 원문 | 원문 | 원문 일치 | 쉐도우 보조 젬·정신력·트리 |
| F113 | The Pandemonius(Lapis Amulet, 52레벨): "Hits against Frozen Enemies treat Monster Elemental Resistances values as inverted", 냉각된 적 실명, Heart of Ice(존재감 범위 냉각) 부여, 냉기 저항 +50~100% | 패치노트 원문(L280~283) + vaal.tools 1.0 툴팁 | 원문 / 툴팁 | 노출·저주와의 적용 순서 미기재 → CQ27 | 쉐도우 덫 엔드게임 장비 |
| F114 | Gloomform(Waxed Jacket, 11레벨, 민첩·지능): "Enemies in your Presence are Blinded", 회피 2배, 회피·ES 100~150% 증가, Shadow Illusion 부여 | 패치노트 원문(L229~233) + vaal.tools 1.0 툴팁 | 원문 / 툴팁 | Stolen Sight 조건 충족 여부 → CQ28 | 쉐도우 인필트레이터 방어·Stolen Sight |
| F115 | The Infinite Pursuit(Bronze Greaves, 16레벨, 힘 23): 이동 속도 15%, 위험 지대 치명타 확률 10~20%·치명타 피해 보너스 50% 증가, Bonespear Field 부여 | 패치노트 원문(L318~321) + 툴팁 | 원문 / 툴팁 | 덫 빌드는 비치명 축이라 우선순위 낮음 | 참고 |
| F116 | 덫 관련 버그 수정: 위험 지대가 큰 적에게 올바른 거리에서 발동하지 않던 문제(L1655), 보조 젬이 고유 발동시키는 스킬의 "발동" 판정(L1680), 지속시간 있는 스킬의 지속 보조 젬 지원(L1681), Elemental Conflux 버프 제거 문제(L1667) | 패치노트 원문 | 원문 | — | 쉐도우 덫 |
| F117 | Eclipse(쉐도우 신규, 13레벨 표기): 어둠을 얻으면 영광 축적, 영광 100 필요. 지속 중 모든 공격이 은신 상태·최대 어둠 소모로 취급, 그림자 지속 정지. **처음 4초 뒤 초당 어둠 6 소모, 매초 40%씩 증가**, 어둠이 바닥나면 종료 / Grim Bargain(정신력 60): 치명타 시 어둠 3(13레벨 표기, 일부 문구 미공개) / Whirling Blades: 20발 + 매복 시 소모한 어둠 1당 1발, 쌍수 시 35% 증폭, 꿰뚫기 강도 250% 증폭 | vaal.tools 1.0 단검 페이지(ExileCon 2026·LumdouN 영상 출처 표기) | 툴팁(사전 체험 유래) | "무한 일식"은 소모가 지수적으로 늘어나므로 어둠 획득 속도가 계속 따라가야 함. 예: 획득 60/초면 소모가 63/초를 넘는 시점(시작 후 약 11~12초)부터 유지 불가(단순 계산, 추정) → 실제로는 재시전 순환일 가능성 | Eclipse 축 검토 |
| F118 | Quecholli(양손 둔기 Crumbling Maul, 38레벨, **힘 68**): 이 무기의 치명타 확률 100%, 치명타 피해 보너스 없음, 치명타 처치 시 폭발 / Voltaic Barrier: 룬 수호 비용, 벽이 0.25초마다 명중, 벽을 지나간 투사체가 명중 시 연쇄 번개 광선 방출(3회 연쇄, 주변 3명 추가) | vaal.tools 고유·스킬 페이지(0.5.5, 1.0 변경 문구 없음) | 툴팁 | 세트 2에 둔 Quecholli의 100% 치명이 세트 1 단검 투사체가 일으킨 광선에도 적용됨 — **대곤님 제공(2026-12-11, 제공됨·내용 미검증)**. 1.0 출시판에서 재확인. 쉐도우(민첩·지능) 시작은 힘 68을 트리로 확보해야 함 | Eclipse 축 검토 |
| F119 | (S23 주장) Eclipse 중 그림자 6개 이상 유지·각 50% 피해 → 피해 3배 / 광선이 투사체 명중 직후 꿰뚫기를 바로 추출 / Plaguefinger 중독으로 추출 폭발 추가 → 투사체당 약 2.9배 / Cadigan's Forge로 룬 수호 자동 확보 | S23 | 전언 | 그림자 피해 수치는 공개 툴팁에서 찾지 못함. 꿰뚫기 1.0 규칙(꿰뚫기를 거는 적중은 추출 불가)과는 모순 없음(광선은 별도 적중) | Eclipse 축 검토 |
| F120 | 공식 1.0.0 트리: 노드 5,593개, 키스톤 38개, 보석 소켓 67개. **Dance with Death 키스톤 없음**(12-11 추가 패치노트의 삭제와 일치). 쉐도우와 몽크가 같은 시작 지점 | S24 | 원문 | preview 데이터. 출시판 재확인 필요 | 전 빌드 |
| F121 | Expert Planning 공식 문구: "Non-Instant Skills **with Cooldowns** have +1 Cooldown Use". 12-08 공식 이미지 전사본에는 "with Cooldowns"가 없었음. Assassin Lethal Venom(20%·20초 → 50%·16초), Reaper's Touch(Unique → Rare and Unique)도 바뀜 | S24 | 원문 | 동결의 덫(6초 2회)·뇌진탕 덫(6초 3회)은 재사용 대기시간이 있어 적용 대상(S26 툴팁). 대조표: build-references/ascendancies-1.0/tree-export-diff.md | 쉐도우 현행판 |
| F122 | Heavy Frost(쉐도우 시작점에서 19점): 빙결 축적 20% 증가 / 빙결된 적에 대한 명중은 0 이상인 원소 저항을 무시 | S24 | 원문 | 해석(평가): 빙결된 적을 치는 Icy Blast에는 관통·노출의 가치가 저항을 음수로 만드는 부분만 남음 | 쉐도우 현행판 보조 젬(Cold Exposure) |
| F123 | 덫·위해 요소 노터블: Engineering Enigma(덫 던지기 스킬 재사용 횟수 +1), Specialty Sapper(위해 요소가 건 빙결·감전 소모 +1회, 재무장 10%), Catalytic Trigger, Clever Construction(덫 레벨 +1·덫 한도 +1), Escalating Mayhem, Efficient Contraptions, 은신 해제로 발동한 덫 강화 3종(Devastating Devices·Prospero's Pact·Careful Planning) | S24 | 원문 | 위치·점수: build-references/passive-tree-1.0/shadow-trap-plan.md | 쉐도우 현행판 |
| F124 | Izaro's Prototype(1.0 툴팁): 토템 10초, 위해 요소를 정지 상태로 붙잡아 적이 발동시키지 못함, 반경 4m 파동 **2.5초마다**(재사용 회복 속도가 주기에 적용), **기폭된 위해 요소 피해 30% 감소** | S26 | 툴팁 | 현행판은 "2초"로 기재 — 출시 후 확인. 30% 감소는 보스 루프 피해 평가를 낮춤 | 쉐도우 CQ1·CQ17·CQ26 |
| F125 | 동결의 덫: 공격, 태그 Cold·Projectile·AoE·Trap·Trigger·Hazard·Fragment, 6초 2회, 1차 폭발 냉기 전환·빙결 축적 300% 증폭. 뇌진탕 덫: 공격, 태그 AoE·Duration·Trap·Trigger·Payoff·Hazard·Wind(Cold 없음), 6초 3회, Icy Blast 공격 피해 250~1217% | S26 | 툴팁 | 현행판 표기(빙결 축적 250% 증폭, Icy Blast 1363%)와 수치가 다름 — 페이지가 "not yet reviewed"라 젬 레벨 기준 차이 가능. 검증 필요 | 쉐도우 CQ3 |
| F126 | 패치노트 12-10·12-11 추가분(2차 정리): Dance with Death 키스톤 삭제, 무기 세트 교체로 면역이 생겨도 기존 상태 이상이 남던 버그 수정, Ambush → Find Weakness(풀 라이프 치명 100% 증폭 삭제 → 치명 약화 5중첩), 중독된 적에게서 꿰뚫기 추출 시 폭발 + Festering Wounds, Original Sin(존재감 안 적 카오스 저항 0), 신규 보조 Sin's Lament·Sand and Death, 석궁 스킬 15종 마나 비용 재설정, 지팡이·마법봉·집중구 접두어 피해 증폭화 | S25 | 전언 | 공식 원문 미확인(F120으로 Dance with Death 삭제만 교차 확인). 신규 보조 2종 효과 문구 미확인 | 쉐도우 꿰뚫기 갈래, 듀얼리스트 세트 교체, 석궁(보류) |
| F127 | 쉐도우 시작 지역 노드 35개는 몽크 문구가 아니라 쉐도우 문구로 치환된다. 예: Essence of the Mountain → Paralysed in Fear(실명 지속 20%, 고정시킨 적 4초 위협, 고정 축적 20%), Flow State → Careful Planning(스킬 속도 5%, 재사용 회복 15%), Life from Death → Reaping(처치 시 생명력 1%, 첫 타격 시 생명력 10), Freeze Buildup 소형 → Immobilisation Buildup | S28 | 원문 | 1·2차 트리(F123 위치 계산 포함)는 몽크 문구로 평가했음. 3차안에서 정정 | 쉐도우 트리 |
| F128 | 1.0 보조 젬(데이터마인): Cold Attunement(냉기 25% 추가, 화염·번개 50% 감소, 티어 1), Cold Mastery(냉기 스킬 +1레벨, 티어 5), Escalating Totems(토템 지속 30%, 초당 스킬 속도 5% 최대 20%, 티어 3), Deatheater(은신 진입 시 시체 15구 소모, 시체당 생명력·마나 1%, 티어 4), Calculated Traps(덫 피해 15% 증폭, 적이 밟아 발동 불가, 기폭 스킬로만, 티어 4), Skitterbots(덫이 달려가 발동, 발동 범위 60% 감소, 티어 5), Uhtred's Constellation(계보, 쿨다운 사용 +2, 회복 50% 감소, 쿨다운 스킬 종류당 8%), Rearm I/II(재무장 Surpassing 25%/35%), Elemental Confluence(구 원소 병기 III, 한글 원소 융합) | S27 | 위키 | "not yet reviewed" 표기 | 쉐도우 보조 젬 |
| F129 | 1.0 고유(데이터마인): Sine Aequo(고정이 축적 50%에서 걸림), The Infinite Pursuit(Lv16 신발, 생명력 80~100, 위해 요소 치명타), Icetomb(Lv16 갑옷, 힘·지능 각 20~30), Enfolding Dawn(정신력 +100, 지능 기본 보너스 없음), Nightwalker(Lv5 신발, 이동 속도) | S27 | 위키 | - | 쉐도우 장비 |
| F130 | Weaver's Trap(티어 13, 요구 52): 장착한 덫을 한 번에 모두 던지고 쿨다운 소모(12-10 설계 때 효과 미공개였음, F48) | S27 | 위키 | - | 쉐도우 보스 시작 운용 후보 |
| F131 | Izaro's Prototype 페이지 문구: 파동이 위해 요소를 "발동시키고 재무장한다(triggering and Rearming)" | S27 | 위키 | CQ26(덫 사용 횟수 소모 여부)는 여전히 미확인. 문구는 반복 발동 자체를 뒷받침 | 쉐도우 CQ26 |
| F132 | Detonate: 깔아 둔 덫을 놓은 순서대로 모두 발동. 은신 중 사용 시 모든 기폭이 매복 취급, 어둠으로 피해 증가. 티어 9(요구 32), 덫 무기 필요, 보조 칸 없음, 범위 증폭 20레벨 30% | S29 | 위키 | F053과 일치(범위 26%→30%는 레벨 차이 추정) | 쉐도우 맵핑·보스 루프 핵심 |
| F133 | 매복 = 은신 중 사용해 은신을 깨는 공격. 어둠: 매복이 모두 소모, 어둠 1당 2% 증폭, 기본 최대 30, 30초간 못 얻으면 감소 | S29 | 위키 | - | 쉐도우 Detonate 개시 |
| F134 | 은신: 대부분의 고유 몬스터는 은신 시 주변을 마구 공격해 찾는다. 탐지 원뿔, 질주 시 즉시 탐지, 실명은 탐지 범위를 크게 줄임 | S29 | 위키 | trap-mechanics-1.0.md 4절 보강 | 쉐도우 보스 루프 |
| F135 | Conceal(1.0 신규 보조): 은신 진입 시 어둠 10 / Beguiling Shades: 탐지 직전 가장 가까운 망령 희생, 1초 탐지 회피, 반복 가능 / Chain Reaction: 덫 피해 25% 감소, 은신을 떠날 때 앞선 덫 1개당 10% 증폭 | S29 | 위키 | - | 쉐도우 연막 보조 젬 |
| F136 | 연막 재사용 대기 9.00초(전 레벨 동일) | S29 | 위키 | **F054와 다름**(캡처 13레벨 7.40초, 이전 vaal 20레벨 7.00초). CQ37 | 쉐도우 은신 몰아치기 빈도 |
| F137 | Scrap Collector(정신력 30, 티어 4): 덫·수류탄 기폭 시 고철 잔해 Surpassing 47~85%, 4개 수집 시 Ordnance 1(덫 재사용 추가 사용), 최대 Ordnance 1 | S29 | 위키 | F106(전언)의 효과를 수치로 확인. "연막이 덫 재사용 초기화"는 여전히 미확인 | 쉐도우 맵핑 정신력 선택지 |
| F138 | Weaver's Trap: 장착한 덫을 한 번에 던지고 각 사용 횟수 소모, 바로 발동하는 덫은 장착 순서(왼쪽부터)로 발동, 장착 수보다 많이 던지면 다음 순서의 덫, 공격 속도 기본 70% | S29 | 위키 | F130 보강 | 쉐도우 버튼 절감(Lv52~) |
| F139 | 동결의 덫 재사용 6초 2회, 뇌진탕 덫 6초 3회·Icy Blast 250~1217% | S29 | 위키 | Icy Blast는 기존 기록 1363%(20레벨)와 다름 — 수치 미확정 | 쉐도우 피해 평가 |
| F140 | 양손검에는 기본 패링이 없다(패링은 버클러·타지·쌍수 검). 예외: Flourished Longsword(33)·Balanced Longsword(79)가 양손검용 패링 부여, 키스톤 Giant's Blood | S30 | 위키 | 기존 듀얼리스트 미확인 1번(쌍검 패링)과 관련 | 듀얼리스트 양손검 |
| F141 | 양손검으로 준비 자세에 들어가는 스킬은 Bloodied Blade·Sand Scour(누르고 있기). 핏빛·모래 자세는 준비 자세로 취급, 함성·표식은 자세 유지 | S30 | 위키 | 읽은 23종 기준 | 듀얼리스트 양손검 |
| F142 | Blade Plunge(양손검 전용, 티어 5): 균열 3개 + 끝 칼날, 채널 최대 4초 점화, 종료 시 모든 매장 칼날 폭발 120%(점화 150% 더), 핏빛이면 피 웅덩이·모래면 원반 | S30 | 위키 | "모든 칼날"의 범위 미확인(다른 스킬이 만든 칼날 포함 여부) | 듀얼리스트 양손검 |
| F143 | 매장 칼날: 분출 78%, 1m, 8초, 기본 한도 10. 만드는 것 Earthrend(+10)·Blade Plunge(+10)·Rain of Steel(+5, 15발)·Blade Eruption(+10). Galvanising Blades II 칼날 1개당 근접 4%(최대 5) | S30 | 위키 | Rain of Steel 이전 저장본 18발·+10은 사전 체험값 | 듀얼리스트 양손검 |
| F144 | 양손검 베이스 내재: Chieftain(47)·Ancestral(76) 매장 칼날 선조 강화, Vampiric(9)·Hungering(67)·Covetous(65) 흡수, Saw Blade(37) 준비 자세 범위, Khanda(77) 방어구 파괴 100~150, Greatsword(73) 사거리 25% | S30 | 위키(poe2db) | - | 듀얼리스트 양손검 |
| F145 | Seething Metal(정신력 30): 2초마다 존재감 안 매장 칼날 1개를 떠다니는 검으로 바꿈 → Blade Plunge가 터뜨릴 칼날을 줄임 | S30 | 위키 | 매장 칼날을 터뜨리는 운용과 충돌 | 듀얼리스트 양손검 |
| F146 | 6레벨 실플레이: 일반 몹은 얼리고 터뜨리기 쉽다(폭발 범위는 더 넓었으면). 보스는 얼리는 데 시간이 걸린다. 맵핑은 될 것 같고 단일 보스 피해가 더 필요하다 | S31 | 관찰 | - | 쉐도우 보스 루프·보조 젬 수정 근거 |
| F147 | 빙결 준비(Primed): 축적이 일반 40%·마법 50%·레어 60%·유니크 70%에 이르면 준비 상태. 빙결은 냉기 적중 피해로 축적, 유니크는 빙결을 2회 더(총 3회) 소모 가능 | S32 | 위키 | trap-mechanics-1.0.md 6절과 일치 | 쉐도우 보스 빙결 |
| F148 | Freezing Mark(티어 7, 요구 22레벨, 민첩·지능): 표식 대상이 빙결 준비 상태에서 맞으면 즉시 빙결, 표식 대상 빙결 축적 28~35% 증폭, 빙결 시 표식 발동 → 10초간 피해의 30%를 냉기로 추가, 재사용 0.5초, 지속 8초 | S32 | 위키(검수됨 2026-09-04) | 표식은 은신을 깨지 않는다(F134 계열) | 쉐도우 보스 빙결 핵심 |
| F149 | 보조: Freeze(티어 2) 빙결 축적 50% 증폭 / Ice Bite I(티어 1) 빙결 시 6초간 피해 25% 냉기 추가, 유니크 빙결 시 50% 더 김 / Cold Exposure(티어 4) 빙결 시 노출 8초 / Deep Freeze 보조 빙결 지속 50% | S32 | 위키 | - | 쉐도우 동결의 덫 보조 |
| F150 | 고정(Immobilised)의 정의에 빙결이 포함된다(빙결·고정(Pin)·강력 기절·감전) | S32 | 위키 | CQ31(고정 축적 → 빙결)을 "적용될 것"으로 기울게 하는 근거. 축적 문구 자체는 미확인 | 쉐도우 트리 시작 노드 |
| F151 | 빙결 축적 출처: Glacial Rune(룬) 30% 증가, 아이템 옵션 31~40%, 트리 Shattering 30%·Deep Freeze 20%(언 적 냉기 저항 -8%) | S32, S24 | 위키·공식 트리 | 룬이 덫 무기에 들어가는지 미확인 | 쉐도우 |
| F152 | 무기 세트를 바꿔도 이미 적에게 건 효과(빙결·축적·노출·실명·표식·방어구 파괴 등)는 정해진 시간이나 조건이 끝날 때까지 유지된다. 예: 석궁 영구 결빙 볼트로 얼린 뒤 덫 무기로 바꿔도 빙결은 풀리지 않는다. 바뀌는 것은 장착 무기가 주는 수치·스킬뿐 | 대곤님 제공(2026-12-12, 플레이 경험) | 제공됨(내용 미검증, 경험 기반) | 세트 교체를 이용한 빙결 보조 설계의 전제. 무기 옵션(예: 단검 최대 어둠)은 해당 세트가 활성일 때만 적용된다는 판단은 별개 | 쉐도우 세트 2, 전 빌드 공통 |
| F153 | 무기 세트: 스킬은 필요하면 다른 세트로 자동 교체해 사용(스킬별 세트 지정 가능). 세트마다 전용 패시브 포인트 | S33 | 위키 | F092와 일치 | 쉐도우 세트 2 |
| F154 | 쌍수 중 쌍수 동작을 따로 밝히지 않은 공격은 무기를 번갈아 쓴다 | S33 | 위키 | - | 세트 2 보조 손 구성 |
| F155 | 무기 불필요: Frost Bomb, Freezing Mark(분류만 장봉), Curtain Call / 단검 필요: Shroud·Ethereal Knives·Batwing Brume·Cobra Lash / Duplicity: 단검+흘려보내기 방패 또는 쌍단검 / Bloodstalker·Eclipse: 아무 근접 무기 | S33 | 툴팁 | - | 세트 2 재검토 |
| F156 | Winter's Bite(고유 단검 Glass Shank, 1레벨, 속성 0): 물리 피해 없음, 냉기 추가, 이 무기 명중이 언 적에게 꿰뚫기 5회, 냉기를 꿰뚫기 강도에 물리처럼 반영, Opening Blow로 빙결, 적 빙결 지속 40~50% 감소 | S33 | 툴팁 | 보스 즉시 빙결 여부 CQ47 | 쉐도우 세트 2 B안 |
| F157 | Opening Blow: 맞기 직전 적 생명이 일반 65%·마법 80%·레어 90%·유니크 95% 이상인 명중 | S33(패치노트 원문 인용) | 위키 | - | B안 |
| F158 | 빙결 기본 지속: 몬스터 4초, 플레이어 2초 | S33 | 위키 | - | B안 빙결 창 |
| F159 | 고유 단검: Seske's Spoon(매복 스킬 치명 확률 100% 증가), Belmund's Bane(61레벨, 꿰뚫기 5회, Batwing Brume), Viper's Pledge(데이터 미공개). 고유 덫 무기 없음 | S33 | 툴팁 | - | 세트 2 |
| F160 | Fidelio(고유 투구, 54레벨, 민·지 42): Curtain Call 부여·표식 발동 시 발동. Curtain Call: 은신·망령·3m 실명, 은신 후 2초 탐지 불가, 재사용 0.5초 | S33 | 툴팁 | CQ50 | 쉐도우 C안 |
| F161 | Ethereal Knives(단검, 티어 1): 10~12발 부채꼴, 다중 명중, 명중 시 꿰뚫기. 은신 중에는 명중하지 않는 유령 단검 | S33 | 툴팁(미검수) | - | B안 원거리 개시 |
| F162 | Taryn's Shiver(고유 지팡이, 속성 0): Freezing Shards 부여(빙결 축적 100% 증폭), 빙결 축적 30% 증가, 언 적 받는 피해 100% 증가 | S33 | 툴팁 | 세트 교체 후 유지 여부 CQ49 | 세트 2 D안 |
| F163 | 석궁 빙결 스킬(Permafrost Bolts·Hailstorm Rounds·Ice Shards·Glacial Bolt)은 20레벨 힘 86·민첩 86 요구. Mist Whisper(속성 0, 빙결 축적 30~50% 증가) | S33 | 툴팁 | - | 세트 2 E안(보류) |
| F164 | 활: Freezing Salvo(Ice Fragment 기폭, 빙결 축적 34~68% 증폭), Snipe(빙결 소모), 민첩만 요구 | S33 | 툴팁 | - | 세트 2 F안(보류) |
| F165 | **Winter's Bite 1.0 드롭 불가 표시**: poe2db 1.0 페이지(Opening Blows 문구 반영)의 Limit 칸이 "Drop disabled". poe2wiki: 드롭 제한, 찬스 불가, 과거 버그로만 획득(0.1.0e 도입) | S34 | 위키 | vaal.tools 표(S33)는 획득 불가 표로 분류하지 않음 → 자료 충돌. 1.0 거래소 매물 확인 필요(CQ52). **세트 2 B안 전제 약화** | 쉐도우 세트 2 B안 |
| F166 | 보스 몬스터는 빙결될 때마다(직접 빙결이든 축적이든) 빙결 상태 이상 기준치가 올라가고, 시간이 지나면 기본값으로 돌아간다. 축적 빙결은 고정 지속, 기준치를 넘긴 명중의 빙결은 피해 비례 지속 | S34 | 위키 | 상승폭·감소 속도 미기재 | 쉐도우 보스 루프(2차 빙결 이후 느려짐), B안 개시 빙결의 대가 |
| F167 | Ventrua(스트리머): 출시일 인필트레이터에서 차율라 몽크로 바꿔 동결의 덫 → 뇌진탕 → (41레벨~) Null Trap. 1막 후 '할 만하지만 과하지 않다', '대부분 보스는 죽기 전에 빙결 두 번 필요' | S34(gamefragger 인용) | 전언(관찰) | 원 발언 영상 미확인 | 쉐도우 보스 루프 평가 기준 |
| F168 | Fidelio(1.0 신규 고유): poe2db에 드롭 제한 표시 없음. Curtain Call 13레벨 부여, '은신이 깨질 때 존재감 안 적 Surprise' | S34 | 위키 | 드롭 위치 미기재 | 세트 2 C안 |
| F169 | Taryn's Shiver: 어디서나 드롭, 찬스 가능(poe2wiki) | S34 | 위키 | - | 세트 2 D안 |
| F170 | 1.0.0 핫픽스(12-11 13:10 PT): 클라이언트 충돌 2건·인스턴스 충돌 4건 수정만. 덫·빙결·은신·세트 관련 변경 없음(검색 시점까지) | S34(GGG 라이브 업데이트) | 원문 | - | 전 빌드 |
| F171 | ZiggyD 영상 관찰(기사 인용): 은신 중엔 덫이 터지지 않아 조합을 깔아 두고 한 번에 터뜨릴 수 있음, Detonate를 은신에서 쓰면 덫이 매복, Cluster+Fire 조합으로 레어에 꿰뚫기 20개. 같은 기사는 Izaro 파동을 '매초'로 적음 | S34 | 전언(관찰 인용) | 기존 F132·F133과 일치. Izaro 파동 주기는 2초(F104·techmagazines)와 충돌 | 쉐도우 맵핑·보스 루프 |
| F172 | metaroad 가이드 주장: 연막을 쓸 때마다 덫 충전 1회 반환. 출처 노드·젬 미기재, 출시일 작성(실플레이 전) | S34 | 전언 | 전직·트리·보조 문구에서 근거 못 찾음 → CQ53 | 쉐도우 연막 가치 |
| F173 | 동결의 덫 20레벨(poe2db): 1차 폭발 217%·빙결 축적 250% 증폭·꿰뚫기 1회 추가 추출·반경 2m, 작은 폭발 8개 44%(1m), Ice Fragments 140%(기폭 2.5초, 1.8m), 재사용 6초 2회 | S34 | 위키(게임 데이터) | F056과 일치·보강 | 쉐도우 동결의 덫 |
| F174 | 1.0.0 Hotfix 4(2026-12-12 00:03 PST): "Shroud is temporarily not able to kill enemies with Hits, and cannot inflict damaging ailments." 같은 핫픽스에 Lumerius 2페이즈 피해 감소 등 | S35 | 원문(공식 X 게시물) | 연막 쿨다운은 처치 시 초기화된다는 설명이 여러 가이드에 있음 → 연막 자신의 처치로 쿨다운을 되돌리는 연쇄가 막힌 것으로 보임(추정). 우리 빌드는 연막을 은신·실명·Detonate 매복용으로만 써서 영향 작음 | 쉐도우 연막 |
| F175 | 공지 없는 수치 변경(전언): Stormblast 20레벨 347%, Galvanic 109%로 조정, 마나 비용이 재장전당이 아니라 발사당으로 바뀜 — 유튜브 빌드 영상 고정 댓글(12-11 수정) | S35 | 전언 | 게임 데이터 미대조. 석궁(위치헌터 Galvanic/Stormblast) 재점검 때 확인 | 석궁 빌드 |
| F176 | 어둠: 매복 공격은 어둠을 모두 써서 어둠 1당 2% 피해 증폭. 기본 최대 30(→ 최대 60%), 30초 동안 얻지 못하면 감소. 매복 = 은신 중 사용해 은신을 깨는 공격 | S36 | 위키 | F132·F133 보강 | 쉐도우 기폭 엔진 |
| F177 | 동결의 덫: 큰 폭발 50~181%, 작은 폭발 6~8개(10~31%), 둘 다 빙결 축적 300% 증폭, 큰 폭발은 꿰뚫기 1개 추가 추출. 꿰뚫기 추출 시 Ice Fragments(45~140%, 기폭 2.5초, 1.8m) 발동. Fragment 일반 규칙은 '동시에 쏜 파편은 한 대상에 하나만'이지만 이 스킬은 '여러 투사체가 같은 대상 명중 가능'(숨은 문구) | S36 | 툴팁(미검수 표기) | F173과 수치 범위 일치(20레벨 값) | 쉐도우 엔진 고리 ② |
| F178 | 연쇄 반응(보조, T3): 덫 피해 25% 감소, 은신을 떠날 때 앞서 터진 덫 1개당 10% 증폭. 적출(T3, 분류 Impale): 명중 시 꿰뚫기 1개 추가 추출. Long Fuse I: 기폭 피해 30% 증폭, 기폭 시간 50% 증가. Uhtred's Constellation(리니지): 최근 8초 사용한 재사용 대기 스킬 종류당 8% 증폭 | S36 | 툴팁 | Long Fuse의 Ice Fragments 적용은 미확인(CQ57) | 쉐도우 보조 젬 |
| F179 | 얼음 쐐기 I: '직접 사용하거나 직접 발동한 피해 스킬' 지원, 빙결 시 6초(유니크 9초) 버프 — 피해의 25%를 냉기로 추가 | S36 | 툴팁 | 덫(적이 밟음·기폭)에도 발동하는지 CQ55 | 쉐도우 엔진 고리 ⑤ |
| F180 | **정정**: 레벨업 순서표 D의 '11레벨 전후 동결의 덫에 Cold Exposure'는 Cold Exposure가 티어 4라 지역 레벨 45 이전 미가공 보조 젬으로 만들 수 없다(티어 기준은 poe2wiki 0.3 자료) | S36·poe2wiki | 위키 | 1.0 미가공 젬 구간 재확인 필요 | 쉐도우 레벨업 순서 |
| F181 | 원소 약화(저주, 티어 7, 22레벨~): 원소 저항 -46~-59%, 1.5초 지연, 8.2~9초, 반경 2~3.1m, 지능 41~157 | S37 | 툴팁 | 보스 적용률 CQ58 | 쉐도우 빙결 가속·딜 |
| F182 | 무기 소켓: 소울 코어 Tzamoto(빙결 축적 60%), Topotante(이 무기 공격 원소 저항 25% 관통), 빙하 룬(무기 냉기 추가, bonded 빙결 축적 30%), Greater Rune of Nobility(무기 공격 10% 노출) | S37 | 게임 데이터 | bonded 조건 CQ59 | 쉐도우 덫 무기 |
| F183 | 고유: Grip of Winter(장갑, 빙결 축적 40~50%, 공격 냉기 추가), Call of the Brotherhood(반지 32레벨, 빙결 축적 20~30%), Vestige of Darkness(투구, 물리 피해도 빙결 축적, 'League: Runes of Aldur' 표시) | S37 | 게임 데이터 | Vestige 획득 CQ61 | 쉐도우 장비 |
| F184 | 트리 D 기준 추가 점수: Exposed to the Cosmos +3(냉기 관통 18%), Careful Planning(47994) +3, Overexposure +6, Biting Frost +7, Inescapable Cold +8(빙결 축적 40%), Hoarfrost +8(Fragment 스킬 빙결 축적 25%), Glaciation +8 | S37 | 계산(graph.py, 프리뷰 트리) | 1.0 출시 트리와 문구 대조 필요 | 쉐도우 트리 |
| F185 | **정정**: Heavy Frost는 언 적에게만 저항 무시 → 빙결 축적(얼기 전 명중)에는 노출·관통·저주가 계속 유효. 'Heavy Frost 이후 냉기 노출·서리 폭탄 무의미'는 빙결 딜 기준으로만 맞고 빙결 가속 기준으로는 틀림 | S37 | 해석(메커니즘) | - | 쉐도우 보조 젬·서리 폭탄 |
| F186 | 아이템 옵션: 덫 무기 덫 스킬 레벨 +2~+5·덫 재사용 회복 32~38%·덫 한도 +1~2, 목걸이 덫 스킬 레벨 +1~+3, 장갑 타락 냉기 관통 10~15%, 지능 주얼 빙결 축적 12~18%·냉기 관통 6~9%, 민첩 주얼 꿰뚫기 최대치 +1~2·추가 추출 6~10%. 빙결 축적 옵션은 완드·지팡이 전용 | S37 | 게임 데이터 | - | 쉐도우 장비 |
| F187 | 관통은 저항을 0 아래로 내리지 못한다(PoB: 저항 > 최소관통(기본 0)이면 max(저항−관통, 0)). Heavy Frost 같은 '음수가 아닌 저항 무시'는 저항 ≥ 0이면 0으로 처리 | S38 | 계산식(PoB) | 게임 실측 미확인 | 쉐도우 트리·저주 |
| F188 | 저주 효과: 마법 15%, 레어 30%, 유니크 50% 적게 받음(poe2db Curses). PoB 기본 보스 원소 저항: 일반 보스 30%, 피나클·우버 50% | S38 | 위키·계산 기본값 | 실제 보스 저항 미확인 | 쉐도우 원소 약화·관통 |
| F189 | PoB 출시판 1_0 트리와 1.0 프리뷰 트리: 일반 노드 연결 5,922개 동일, 문구 차이는 Prospero's Pact·Careful Planning(47994) 2개 | S38 | 데이터 대조 | - | 트리 계산 기준 |
| F190 | 출시 몇 시간 전 공지 없는 듀얼리스트(검) 너프 주장: 회오리바람 계수 약 절반, 메아리 타격 잔상 2→1·격분 필수, 세계 절단자 추가 단계당 증폭 200%→150%(실 DPS는 더 감소, 방송인 추측), 피 묻은 칼날 흘려보내기·격분 필요(모발리틱스). 섀도우도 너프됐다는 언급은 있으나 구체 항목 없음, 덫 스킬 언급 없음 | S39 | 전언 | 우리 덫 수치는 출시 후 게임 데이터(vaal·PoB dev 1.0 추출)라 이미 반영된 값. 출시 전 자료(F056 등)와 동결의 덫 수치 일치(F173) | 듀얼리스트(참고), 쉐도우 덫 영향 없음 추정 |
| F191 | S39 13:02 구간 자막 "듀얼리스트와 섀도우 단검과 검에 뭐 더은 쓸만은 하다고 하는데 뭐 좋다고 안 하더라고요"('더은'=덫은, 자막 오인식 정정). 방송인 본인은 덫을 하지 않았고 전해 들은 말로 전함. 이유는 말하지 않음. 5:15 구간에서 레벨 88 인필트레이터 상위권을 두고 단검 빌드가 아닐 것이라고 말함 | S39 | 전언 | 이유는 영상에 없음. S40·S41로 원인 추적 | 쉐도우 덫 평판 |
| F192 | 인필트레이터는 전체 캐릭터의 12%(2위, 1위 Master at Arms 16%). 인필트레이터 무기 구성 덫 57%·쌍단검 36%. 주 스킬 Freezing Trap 54%, Dart Traps 47%, Concussive Trap 45%, Shrapnel Trap 41%, Null Trap 28%, Cluster Trap 23%. 전체 스킬 사용률 Shroud 93%, Shrapnel Trap 93%, Freezing Trap 74%, Concussive Trap 71%. 정신력 Scrap Collector 66%, Herald of Ice 62%. 전직 Expert Planning 82%, Lord's Labyrinth 65%, Maligaro's Workshop 20%, Grand Heist 7% | S40 | 관찰 | 출시 1일차 스냅샷, 이후 변동 가능 | 쉐도우 현행판(구성이 다수 유저와 거의 같음, Grand Heist만 소수) |
| F193 | 리그 레벨 상위 100명(Lv90~96) 중 인필트레이터 6명(전체 점유 12% 대비 절반). 상위는 Gemling Legionnaire 19, Deadeye 12, Warbringer 11. 쉐도우·듀얼리스트 다른 전직은 Assassin·Duelist 0, Master at Arms 1 | S40 | 관찰 | 상위 레벨은 레이서 선택에 좌우되므로 강약의 직접 증거는 아님(추정) | 덫 '할 만하지만 최상위는 아님' 판단 근거 |
| F194 | 인필트레이터 레벨 상위 100명 중 90명이 poe.ninja DPS 칸이 '-'(계산 불가). PoB가 덫 무기를 계산하지 못하는 상태(F 계열 PoB 점검과 일치) | S40 | 관찰 | 덫 빌드는 수치로 강함을 보여 주기 어려움 → 평가가 보수적으로 나오는 원인 중 하나일 가능성(추정) | 쉐도우 덫 수치 검증 대기 |
| F195 | 레벨 1~9: 동결의 덫 피해가 좋지 않음. 파편+동결을 같이 써야 그나마 피해가 나오지만 사용 횟수 제한과 재사용 대기 때문에 연막·천상의 단도·맹독 타격으로 약 9레벨까지 진행 | S41 | 관찰 | 모발리틱스 레벨링 가이드(초반 덫 범위 작음, 뇌진탕 전 단일 딜 약함), Allie 가이드(재사용 대기 회복 노드 전엔 단검이 나을 수 있음)와 같은 방향 | 쉐도우 현행판 1~10레벨 구간 |
| F196 | 보스 순환: 서리 폭탄 → 동결의 징표 → 원소 약화 → (파편 2 + 동결 1)을 동결될 때까지 반복 → 뇌진탕 3회. 은신 기폭 시 연막을 보스 옆에 써야 함(보스 위에 쓰면 은신 해제). 뇌진탕 Icy Blast 계수 16레벨 844%, 20레벨 약 1,200% | S41 | 관찰(수치는 이미지 미확인 자막 발언) | 우리 엔진 문서의 무은신 기본 순환과 같은 골자. 원소 약화는 미결정 항목 | 쉐도우 현행판 보스 루프 |
| F197 | Target: Maligaro's Workshop의 신경독소(행동 불가)가 걸려 있는 동안 동결 축적이 쌓이지 않아 Lord's Labyrinth로 바꿨다는 실전 관찰 | S41 | 관찰 | 노드 문구(shadow.md): 꿰뚫기 추출 카오스 범위 피해가 신경독소 부여, 100%면 5초 행동 불가. 축적 차단 자체는 미검증 | 우리 전직은 Labyrinth·Grand Heist·Expert Planning이라 해당 없음. Maligaro's Workshop을 넣지 않는 근거 보강 |
| F198 | 연막 사용 시 덫 1회분 충전, 처치 시 연막 재사용 대기 초기화(맵핑) | S41 | 관찰 | Hotfix 4(F174)로 연막 자체 처치 불가 상태와 함께 확인 필요 | 쉐도우 현행판 맵핑 루프 |
| F199 | 동결 축적 = 2.1×피해/경직 한계치, 동결마다 한계치 +500%·14초·중첩. 감전 1.7·+500%·15초, 고정 4.2, 강타 기절 0.58 | S42 | 원문(상수)·코드 | 게임 실측 검증 필요(CQ64). F166을 수치로 구체화 | 쉐도우 덫 전체: 동결 축적 투자는 제곱근 수익 |
| F200 | 보스 경직 한계치: 고유 ×6, 맵 보스 추가 ×3.13, 피나클 ×9.38. 상태이상 한계치(점화·충격 확률)에는 고유 배율 없음 | S42 | 코드(PoB 설정) | 83레벨: 상태이상 74,191 대 맵 보스 경직 467만 | 점화·충격은 보스에게 상대적으로 쉬움(추정, CQ67) |
| F201 | 점화 = 명중의 초당 20%·5초, 대상당 최강 1개. 점화 확률 = 20×화염 명중/상태이상 한계치, 8초간 누적 | S42 | 원문·코드 | 패치노트 기본 5초와 일치 | 화염층 |
| F202 | 고유 몬스터 노출 효과 50% 감소(F188 저주 50% 감소와 같은 묶음) | S42 | 코드(PoB) | freeze-amplifiers 문서의 노출 가치 하향 필요 | 서리 폭탄·노출 노드 |
| F203 | 1.0 데이터에 감전을 소모하는 스킬 없음. Specialty Sapper의 감전 추가 소모 문구는 현재 쓸 곳이 없다 | S42 | 원문(데이터) | 고유·전직 효과는 미확인 | 감전 축 제외 근거 |
| F204 | 독 덫: 가스 구름(8초), 기폭기에 맞으면 634% 화염 폭발, 3회/3초. 화염 덫: 398%, 점화 확률 300%·효과 150% 증폭, 기폭기 속성, 2회/6초 | S42 | 원문(데이터) | 구름-기폭 상호작용 실측 필요(CQ65) | 화염층 |
| F205 | Weaver's Trap: 넣은 덫을 순서대로 한 번에 투척, 공격 속도 70%, 비용 70%, 넣은 스킬 재사용 대기 회복 3~10%, 13티어. 정신력 비용 표기 없음 | S43, S42 | 툴팁 | poe.ninja는 정신력 젬으로 분류. 넣은 덫의 개별 보조 유지 여부 미확인(CQ66) | 화염층 버튼 문제 |
| F206 | Weaver's Trap 사용 인필트레이터 669명, Weaver 연결 젬: 화염 덫 76%, 독 덫 45%, 동결 덫 43%, 집속 덫 40%, 원소 병기 II 31%, Brutality II 23%, 재무장 II 21%. 정신력 Frostflame 20% | S44 | 관찰 | 독립 결론(화염층) 확인용. 겹침 공개 | 화염층 |
| F207 | 비교 모델(상대값): 화염층 + Weaver로 보스 피해 약 1.8~2.0배, Tul's(뇌진탕) +11~18%, 충전(Charge Inhibitor) +4~9%. 동결 축적 증가 100%→2,000%에서 동결 9→19회 | 자체 계산(build-references/sim/trap_engine_sim.py) | 평가(모델) | 가정 의존. PoB 덫 계산 지원 후 재검증 | 쉐도우 덫 돌파 검토 |
| F208 | 같은 스킬에 같은 계열 보조 2개 금지. 다른 스킬에는 같은 보조를 따로 쓸 수 있다. 정신력 예약을 늘리는 보조는 등급별 전체 1개, 계보 젬은 각 1개. 메타 젬의 보조는 메타와 그 안의 모든 스킬에 연결. 스킬 젬 기본 9개 장착 | S45 | 위키 | 모바일 요약의 "같은 보조 젬은 캐릭터 전체에서 하나만"은 오류로 정정 | 쉐도우 덫 보조 배치 |
| F209 | 보조 계열: 원소 병기 I·II·원소 융합 = Elemental Armament, 재무장 I·II = Rearm, 툴의 고요 = Breachlord, 우트레드의 별자리 = Second Wind, 밀려오는 폭풍·범위 집중 각자 | S42(Gems.lua) | 원문(데이터) | — | 뇌진탕 5칸 충돌 없음 |
| F210 | 티어·요구치: 화염 덫 5티어(14레벨), 독 덫 7티어(22레벨), 엮는 자의 덫 13티어(52레벨, 20레벨 민첩·지능 86). 툴의 고요·우트레드의 별자리 65레벨. 한글: 엮는 자의 덫, 툴의 고요, 밀려오는 폭풍, 이글거리는 화염 II, 점화 III | poe2db us/kr | 툴팁 | — | 혼합안 성장 루트 |
| F211 | 덫 무기 베이스 이름·옵션: Lead Trap 48(40–61, 재무장), Heavy Trap 77(59–88, 재무장), Masterwork Trap 78(43–71, 덫 한도 +1), Mechanised Trap 79(41–75, 사용 +1), Brazier 21·Arsonist's 75(점화 전파), Conduit 38·Voltaic 78(Conduit 스킬) | S42(Bases/traptool.lua) | 원문(데이터) | 모바일 요약 무기 표는 옛 판 | 무기 진행 |
| F212 | 원소 관통(지능 +5): 원소 저항 30% 관통. 1.0에서 냉기·화염·번개 관통 보조는 얻을 수 없게 되고 원소 관통으로 바뀜. Fire Penetration II(화염 저항 무시)도 얻을 수 없음 | poe2db Elemental_Penetration·Fire_Penetration_II | 툴팁(변경 이력) | — | 화염층 저항 처리 |
| F213 | 번제(Immolate, 3티어, 힘 +5): 점화된 적에게 피해의 30%를 화염으로 추가 획득, 보조받는 스킬은 점화 불가 | poe2db Immolate, S42 | 툴팁·원문 | Icy Blast 적용은 미확인(CQ73) | 두 층 연결 후보 |
| F214 | 화염층 보조 비교(판단 모델): 범위 집중 ×1.30, 원소 관통 ×1.27(맵)~×1.32(피나클), Topotante 보유 시 ×1.04~×1.21, 원소 병기 II ×1.25, 밀려오는 폭풍 ×1.24, 재무장 II ×1.14 | 자체 계산 | 평가 | — | 엮는 자의 덫 5번 칸 = 원소 관통 |
| F215 | 덫 스킬(파편 덫·화염 덫 등)과 덫이 발동하는 스킬은 skillTypes에 Attack이 있다. "공격 피해 증가" 노드가 덫에 적용된다 | S42 | 원문(PoB 데이터) | Skills/other.lua | 트리 재점검 |
| F216 | 트리 전수 재점검(판단 모델): 도달 가능 노터블·키스톤 1,036개 전부 분류, 6칸 영역 ILP 7회 민감도 실행. 모든 가정에서 추가되는 노드는 Echoing Flames·Killer Instinct·Nature's Bite·Weak Points, 6/7은 Fate Finding. 빙결 3종 대 Honed Blade는 가정에 따라 갈림 | 계산 | 평가 | shadow-trap-tree-fullscope-recheck-2026-12-13.md | 쉐도우 혼합안 트리 |
| F217 | 대곤님 결정(2026-12-13): 보수안 채택 → 트리 6차안 G(final-lv90-ilp-h-R6-lockcdr2.json). vaal.tools 가져오기 113/125, 전직 8/8 확인 | 사용자 | 결정 | passive-tree-1.0/shadow-trap-levelup-order-g.md | 쉐도우 혼합안 트리 |
| F218 | 반경(10=1m): 동결의 덫 첫 폭발 20·작은 폭발 10, 뇌진탕 충격파 32(물리)·Icy Blast 20(냉기 전환), 얼음의 전령 폭발 16. 범위 확대 I 35%·II 45%. 얼음의 전령은 '전령이 아닌 공격 명중'으로 깨뜨린 적만 폭발(전령 폭발끼리 연쇄 없음) | S42 | 원문(PoB 데이터) | act_int.lua·sup_int.lua | 쉐도우 맵핑 연쇄 |
| F219 | 대곤님 결정(2026-12-13): 맵핑에서 동결의 덫은 범위 확대가 필요 → 5번 칸 깨지기 쉬운 방어구를 범위 확대 I→II로 교체 | 사용자 | 결정 | shadow-trap-build-hybrid-2026-12-13.md 3절 | 쉐도우 보조 젬 |
| F220 | 대곤님 게임 관찰(2026-12-14, 약 30레벨대): 얼어붙은 악의(얼음의 전령)로 나온 얼음 파편이 언 적을 깨뜨리면 얼음의 전령 폭발이 다시 일어난다. 현재는 범위·피해가 작아 연쇄가 여러 번 이어지지는 않지만 효과는 있음 | 사용자 | 관찰 | shadow-trap-build-hybrid-2026-12-13.md 4절 | 쉐도우 맵핑 연쇄 |
| F221 | Multitrap(보조): 덫 1개 추가 투척, 피해 30% 감소, 마나 배수 150%, 던진 덫마다 사용 횟수 1 소모 | S42 | 원문(PoB 데이터) | sup_dex.lua | 덫 보조 후보 |
| F222 | Contingency Plan(스킬): 재사용 5초·1회, 버프 동안 덫 동시 설치 한도 증가, 은신 유지 / Scrap Collector(유지형, 정신력 30): 덫 기폭 시 고철 잔재 → 주우면 Ordnance로 덫 사용 횟수 추가 | S42 | 원문(PoB 데이터) | act_int.lua | 덫 한도·쿨다운 |
| F223 | 화살침 덫(전직 스킬)에 보조 젬 장착 가능(인필춘삼이 적출·Living Lightning II·시듦의 손길·카오스 동조 장착) | S46 | 관찰 | external-builds/ninja-infiltrator-inpilchunsam-2026-12-14.md | 화살침 덫 |
| F224 | 인필춘삼 구성: 말리가로·군주의 미궁·전문적인 계획(이자로 없음), 물리·카오스 덫, Heavy Trap 재무장 무기, 장신구에 '공격에 번개 피해 추가' 다수. 성능 수치 없음 | S46 | 관찰 | 같은 문서 | 외부 대조 |
| F225 | 격노(Rage): 기본 최대 30, 격노 1당 공격 피해 1% 증폭(more, 덫 포함), 마지막 획득 4초 뒤부터 초당 5씩 감소. 격노 I~III 보조는 근접 공격 명중 시 격노 획득(III은 5), Inner Rage는 어둠 소모량의 100%를 격노로, Dark Torture는 어둠 30을 써서 은신 공격으로 취급. 연막(Shroud)은 근접 공격 판정(재사용 9초) | S42 | 원문(PoB 데이터) | Misc.lua·CalcPerform.lua·act_int.lua·sup_*.lua | 쉐도우 피해 증폭 후보 |
| F226 | 인필춘삼은 연막에 Inner Rage·Dark Torture·격노 III·은폐를 달아 격노를 쌓는다 | S46 | 관찰 | external-builds/ninja-infiltrator-inpilchunsam-2026-12-14.md | 쉐도우 피해 증폭 후보 |
| F227 | 대곤님 결정(2026-12-14): 은신 없는 빌드를 계속 판다. 연막 격노 구성(Inner Rage·Dark Torture·격노 III)은 채택하지 않음. 연막은 이동·실명용으로 유지 | 사용자 | 결정 | shadow-trap-build-hybrid-2026-12-13.md | 쉐도우 방향 |
| F228 | 화살침 덫 보조 후보 수치: Cold Attunement(피해의 25%를 냉기로 추가 획득, 화염·번개 50% 감소), Freeze(빙결 축적 50% 증폭), Elemental Armament I 20%·II 25%(공격 원소 피해 증폭), Chain I(연쇄 +1, 연쇄 후 30% 감소), Pierce II(100% 관통) | S42 | 원문(PoB 데이터) | sup_*.lua | 화살침 덫 보조(CQ77) |
| F229 | 진홍철(Crimson Iron): 고른 옵션이 무작위 고정(Fractured) 옵션으로 바뀐다. 2차 자료(timesaver, 2026-12-08) 설명과 대곤님 게임 확인(2026-12-14, '무작위')이 일치. 처음 '더 좋아진다'로 기록했다가 같은 날 정정 | 사용자·S47(timesaver.gg/blog/poe2-reforging-crimson-iron-bloodvials-1-0) | 관찰 | — | 장비 제작 |
| F230 | PoB 1.0 데이터에 고유 덫 무기 없음. 혼합안 관련 고유: Grip of Winter·Call of the Brotherhood·Polcirkeln·Vestige of Darkness·Heatshiver·Blessed Bonds·The Taming·The Coming Calamity·The Pandemonius·Leopold's Applause·Ligurium Talisman·Sands of Silk(수치는 shadow-uniques-2026-12-14.md) | S42 | 원문(PoB 데이터) | Data/Uniques/*.lua | 쉐도우 장비 |
| F231 | 대곤님 게임 관찰(2026-12-14): 엮는 자의 덫으로 독 덫·화염 덫을 함께 던지면 둘이 동시에 터져, 독 구름이 생기기 전에 화염 덫이 터지므로 구름 폭발이 일어나지 않는다. 또 빙결 후 엮는 자 → 뇌진탕 순서는 빙결 시간 안에 다 넣기에 빠듯하다 | 사용자 | 관찰 | shadow-trap-build-hybrid-2026-12-13.md 4절 | CQ65 일부 |
| F232 | 대곤님 게임 관찰(2026-12-14): 덫 한도(기본 5)가 찬 상태에서 6번째 덫을 던지면 가장 먼저 깔린 덫이 터지지 않고 그냥 사라진다 | 사용자 | 관찰 | trap-mechanics-1.0.md | 덫 한도 운용 |
| F233 | 대곤님 게임 관찰(2026-12-14): 파편 덫(무기 부여)은 마나 소모 0. 보조 젬 비용 배수가 붙어도 0으로 추정 | 사용자 | 관찰 | — | 파편 덫 운용 |
| F234 | 대곤님 게임 확인(2026-12-14): 다중 사격 보조를 화살침 덫(투사체 태그)에 장착할 수 있다 | 사용자 | 관찰 | shadow-trap-build-hybrid-2026-12-13.md 3절 | 화살침 덫 보조 |
| F235 | 대곤님 플레이 보고(2026-12-14, 캠페인 50레벨대): 엮는 자의 덫(화염층)을 쓰지 않아도 보스는 두 번째 빙결에서 처치. 첫 빙결에서 보스 생명력 50~80% 감소 | 사용자 | 관찰 | shadow-trap-build-hybrid-2026-12-13.md | 쉐도우 보스 성능 |
| F236 | 영상 전언(S48): 1.0 신규 플라스크 '피의 요람'은 충전 없이 계속 사용, 개정된 Keelhaul(용골쓸기) 벨트는 플라스크 사용 시 냉기 주문 Geyser 발동(최대 40개 유지), 원죄로 원소→카오스, Withering Disintegration으로 받는 피해 증가, 프로스페로의 동전(어쌔신 전용)으로 다른 전직 노드 차용, 2번 무기 십자 베기로 암살자의 징표 강제 발동 | S48 | 전언 | — | 외부 참고 |
| F237 | poe2db 고유 목록에서 찾은 혼합안 후보: Temporalis(스킬 재사용 -1~-2초), Hinekora's Will(33% 확률로 재사용 대기 미소모), Yoke of Suffering(원소 상태 이상 종류당 받는 피해 15~20% 증가), Hyrri's Ire(피해 10~20% 냉기 추가). PoB 개발판 고유 데이터에 1.0 고유가 빠져 있음(F230 범위 한계) | S49(poe2db.tw/us/Unique_item, 2026-12-14) | 원문(데이터) | shadow-uniques-2026-12-14.md | 쉐도우 장비 |
| F238 | 대곤님 결정(2026-12-14): 엮는 자의 덫은 쓰지 않는다. 화염층 없음 → 뇌진탕 밀려오는 폭풍 제외, 트리 G Echoing Flames 효과 불확실(CQ79) | 사용자 | 결정 | shadow-trap-supports-5slot-2026-12-13.md 개정 3 | 쉐도우 보조 젬·트리 G |
| F239 | 젬 품질: 동결의 덫 = 품질 1%당 작은 폭발 +0.1회(20% → +2회), 뇌진탕 덫 = 품질 1%당 범위 +1%. 세공사의 프리즘은 동결의 덫 먼저 | PoB dev act_int.lua + 대곤님 게임 툴팁 확인(2026-12-15, 동결의 덫) | 툴팁 | 동결의 덫 확인됨, 뇌진탕은 PoB 데이터만 | 쉐도우 젬 품질 |
| F240 | 관통은 저항을 0 아래로 내리지 못한다(PoB dev CalcOffence calcPenResist: minPen 기본 0). 저항 감소(결빙 −8%, 노출)는 별개. PoB 기본 적 저항 추정값: 일반 0, 맵 보스 원소 30%, 피나클 50%. 뇌진탕 냉기 관통 = 우주 노출 18% + 원소 관통 보조 30% = 48% → 맵 보스·피나클 모두 0까지 이미 도달(추정) → 주얼 냉기 관통은 뇌진탕에 추가 이득 없음, 동결의 덫(관통 18%)에만 일부 | PoB dev 1.0 Modules/CalcOffence.lua, ConfigOptions.lua | 원문(코드) / 보스 저항은 PoB 기본값(게임 확인 아님) | 확인됨(PoB 계산식), 보스 저항 검증 필요 | 쉐도우 주얼·장비 선택 |
| F241 | 보스전 영상(맵 보스 자르 왈리, 12-15): 빙결 지속 약 3~4초, 뇌진탕 사용 횟수 5·동결의 덫 4·파편 덫 6, 빙결당 Icy Blast 2~3회 사용(첫 투척이 빙결 1~1.5초 뒤, 0.5초 간격), 꿰뚫기 최대 20 표시, 빙결 축적 % 아이콘과 남은 소모 횟수 표시 존재 | 대곤님 녹화 영상 | 관찰(이미지 판독) | boss-video-analysis-2026-12-15.md | 쉐도우 보스 루프 |
| F242 | 보스 디버프 아이콘 툴팁(12-16 영상): 녹색 인형=중독, 붉은 다리 −15%=힘줄 절단(회피 감소·이동 감속), 눈꽃=동결의 징표, 불꽃 %=인화성, 붉은 식물(최대 20)=곪아 터진 상처(중독 효과 증폭). 보스에게 냉각 아이콘 없음. 빙결 중 왼쪽 숫자는 뇌진탕을 맞을 때마다 1씩 감소 → 남은 빙결 소모 횟수로 추정 | 대곤님 녹화 영상 | 툴팁(이미지 판독) / 숫자 의미는 관찰 | boss-video-analysis-2026-12-15.md 2차 | 쉐도우 보스 루프·장비 판단 |
| F243 | 플라스마 폭발(티어 13): 20레벨 명중 33.89배·지형 폭발 12.25배, 공격 시간 +2초(집중), 추가 투사체는 부채꼴로 퍼짐, 장전 1발 | S50 | 원문(데이터) | 확인됨(데이터), 툴팁 대조 전 | 석궁 보스 딜 |
| F244 | 파편 탄환(티어 1): 볼트 10개 각 0.72배. 빙결 적에 맞은 볼트가 빙결 소모 → 얼음 폭발 14.29배(냉기 100%) | S50 | 원문(데이터) | 확인됨(데이터). 볼트별 소모 여부 검증 필요(CQ80) | 석궁 빙결 파쇄 |
| F245 | 영구 결빙 볼트(티어 1): 볼트 10개 각 0.49배, 빙결 축적 504% 증폭, 냉기 80% 전환 | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 빙결 파쇄 |
| F246 | 석궁 폭발형 배율 레벨당 약 ×1.077(+2레벨 ×1.16, +4레벨 ×1.35), 영구 결빙 레벨당 약 ×1.04 | S50 | 원문(데이터) | 확인됨(데이터) | 젬 레벨 가치 |
| F247 | 젬링 Implanted Gems: 힘·민첩·지능 요구 스킬 +2 중 하나를 고르는 선택 노드 → 석궁 젬 +2레벨. 12-16 개정 2까지 '+4'로 기록한 것은 오류(선택지 3개를 노드 문구 하나로 합쳐 읽음) | S50 | 원문(데이터) | 확인됨(TreeData isMultipleChoiceVariant, 코퍼스 poe2db isMultipleChoice) | 석궁 젬링안 |
| F259 | 젬링 Advanced Thaumaturgy 품질 효과(1.0 PoB altQualityStats): 플라스마 투사체 +0.1/품질, 폭발 유탄 투사체 +0.1/품질, 태풍 파열 장전 +0.1/품질, 파편·영구 결빙 재장전 5%/품질, 고속 탄환 물리 1%/품질 증폭. 1.0 패치노트 젬링 절(79줄 너프·변경)에 이 스킬들은 없음(석궁 관련 변경: 신속한 사격·우박폭풍·빙하 볼트·집속 유탄·동결의 징표) | S50, 1.0 패치노트 gemling-legionnaire 절 | 원문(데이터·패치노트) | 확인됨. 플라스마 3발 명중은 검증 필요(CQ83) | 석궁 젬링안 |
| F260 | 1.0 트리 치명 확률 증가는 거의 없음: 노터블 직접 증가 0개(조건부·감소 7줄), 소형 3개. 치명 피해 보너스 노드는 44줄 이상 유지 | S50, poe2db | 원문(데이터) | 확인됨 | 석궁·치명 판단 |
| F261 | 기본 치명 피해 보너스 100%. Critical Weakness 1스택당 치명 확률 +1%p, 최대 10. 데드아이 Bullseye 표식 소모 시 10스택 | S50, poe2db | 원문(코드) | 확인됨(PoB) | 치명 계산 |
| F262 | 용병·듀얼리스트 시작점이 석궁 노드 무리와 가장 가깝다(Heavy Ammunition 10칸, Specialised Shots 9칸, Full Salvo·Power Shots 19칸). 치명 피해 노드 무리는 레인저·쉐도우·템플러·워리어 쪽 | S50, poe2db | 원문(그래프 거리) | 확인됨 | 석궁 직업 선택 |
| F263 | 트리 60점 탐욕 배분 시 시작점별 피해 증가 합계 약 380~530%, 최종 딜 차이 약 ±15% | S50, poe2db | 계산 | 어림(탐욕 근사) | 석궁 직업 선택 |
| F264 | 새 탄창 1%/최근 8초 재장전 볼트, 신속 장전 2%/최근 4초(PoB 변수는 6초) — 상한 없음 | S50, poe2db | 원문(데이터·코드) | 확인됨, 시간창 검증 필요(CQ91) | 석궁 보조 |
| F265 | 연사형 석궁 스킬에 projectiles_crossbow_barrage 속성 — 추가 투사체가 같은 대상에 연달아 발사되는 방식으로 보임(플라스마만 퍼짐 명시) | S50, poe2db | 원문(데이터) | 데이터 확인, 동작 추정(CQ90) | 데드아이 배율 |
| F266 | 플라스마 호환 보조: Multishot II(+2·피해 25%↓·속도 20%↓), Burgeon II(집중 최대 40%), Overchannel, Dauntless. Hyrri's Draw는 데이터상 호환이나 설명은 '활 공격' | S50, poe2db | 원문(데이터) | 확인됨, Hyrri 실제 장착 검증 필요 | 플라스마 보조 |
| F267 | Rakiata's Flow: 강화된 스킬 명중이 원소 저항을 반전/무효로 취급. 비상 재장전 강화 탄약과의 상호작용 추정 | S50, poe2db | 원문(데이터) | 상호작용 검증 필요(CQ94) | 피나클 원소 |
| F268 | 위치헌터 집중력 = 최대 생명력 30%, 명중 피해만큼 감소, 손실 비례 최대 40% 증폭 → 보스 평균 ×1.3 안팎 | S50, poe2db | 원문(데이터) | 평균은 추정 | 석궁 전직 비교 |
| F269 | 석궁 고유 7종(1.0): Mist Whisper, Rampart Raptor(최근 재장전 시 탄약 무소모 — 탄창 보조와 충돌), Double Vision(치명 +5%·레인 +1), Ancestral Arbalest, The Last Lament, Redemption, Penance | S50, poe2db | 원문(poe2db) | 확인됨 | 석궁 무기 |
| F270 | 치명·관통 고유(poe2db 2026-10-23 저장본, 1.0 이전 판): Maligaro's Virtuosity(치명 피해 보너스 250%), Northpaw(무기 기본 치명 7%), Sandstorm Visage(매초 Critical Weakness), 치명 확률 투구들, Ungil's Harmony, Leopold's Applause(관통 −50%까지) | S50, poe2db | 원문(1.0 이전) | 1.0 문구 검증 필요(CQ93) | 치명·관통 경로 |
| F271 | 투사체는 한 발에 한 번 맞는다. 퍼지는 여러 발은 가까이 붙어야 다 맞힐 수 있다 | 대곤님(12-16) | 관찰 | 제공됨(내용 미검증) | 플라스마 다발 운용 |
| F272 | 연사형 석궁 스킬(예: 방어구 관통 탄환)도 한 발에 한 번 맞고 쏘는 대로 거의 다 맞는다(정확도에 따라 다름) | 대곤님(12-16) | 관찰 | 제공됨(내용 미검증) | 데드아이 연사 배율 |
| F273 | 보스를 얼린 뒤 가까이 붙는 운용이 가능하다 | 대곤님(12-16) | 관찰 | 제공됨(내용 미검증) | 석궁 빙결 접근 플라스마 |
| F274 | 머신건 위치헌터(0.4): APR 맵핑·HVR 보스·영구 결빙 마무리·비상 재장전, 위치헌터 무기 세트 100점으로 세트 1 공격 속도/세트 2 보스 트리, Maligaro's Virtuosity·Ryslatha's Coil·마무리 타격 기준 증가 투구, 약 8디바인 | S51 | 전언 | 1.0 미검증 | 석궁 물리 후보 |
| F275 | 고속 탄환 Riven Armour: 완전 파괴된 적에게 들어가는 명중에 고속 탄환 물리 피해의 5%를 물리 피해로 추가(0.3.0), 1.0에서 완전 파괴(15초) 동안 유지·갱신 | poe2db 고속 탄환 버전 기록 | 원문(데이터) | 확인됨(문구). 추가 피해가 다른 스킬의 배율을 받는지 검증 필요(CQ95) | 석궁 물리 엔진 |
| F276 | Culling Strike 기준: 일반 30%·마법 20%·레어 10%·유니크 5%(명중 전 판정). Decimating Strike: 가득 찬 생명력 적에게 명중 시 생명력 5~30% 제거(명중 전) | poe2db 키워드, poe2wiki | 원문(데이터) | 확인됨(문구). 유니크 대상 비율 검증 필요(CQ96) | 위치헌터 보스 배율 |
| F277 | 1.0 패치노트: ① 석궁 탄약은 다른 탄약을 쓰는 동안 뒤에서 재장전(콤보용), ② 빙결·속박은 여러 번 소모 가능(일반·마법 1, 레어 2, 유니크 3, 다 소모할 때까지 면역 없음), ③ Pandemonius 개편: 얼어 있는 적에게 명중 시 몬스터 원소 저항을 반전으로 취급, ④ 플라스마 +2초가 '총 공격 시간'에서 '추가 공격 시간'으로 바뀌고 90% 충전 후 취소 불가, ⑤ 파편 탄환 유니크 대상 폭발 50% 증폭 삭제 | 1.0 패치노트(crossbow-skill-changes:2·7·16, player-changes:24, unique-items:178·180) | 원문 | 확인됨(패치노트 문구) | 빙결 접근 플라스마 성립 조건 |
| F278 | 시뮬레이션(120초, 젬링, F199 한계치 규칙·저항 반영): 파편 빙결만 맵 19~20/피나클 16~17 W/초(빙결 7~8회), 원거리 플라스마만 48/40, 빙결 접근+원거리 플라스마 50~64/41~52, +Pandemonius 60~78/61~79. 앞서 쓴 파편 빙결 66~73(4초 빙결 가정)은 과대 | 계산 | 계산(추정) | F199(CQ64) 실측에 의존 | 석궁 후보 순위 |
| F279 | 젬링 품질의 플라스마 투사체 증가는 0.5부터 존재(poe2db 0.5.1: 품질에서 투사체 1개 덜 받던 버그 수정). 영구 결빙+파편 '얼리고 깨기'는 0.x부터 널리 쓰인 레벨링·스타터 조합. 얼려서 붙는 다발 플라스마+Pandemonius 조합은 검색 두 번 범위에서 못 찾음 | S52 | 원문(버전 기록)·전언 | 존재 여부는 검색 범위 한정 | 빙결 접근 플라스마 독창성 판단 |
| F280 | 시뮬레이션: 플라스마를 냉기로 전환(Call of the Brotherhood)하면 빙결 축적은 늘지만 F199 한계치 규칙으로 빙결 횟수는 거의 같고, 원소 집중 제외·냉기 관통 부족으로 맵 45/피나클 35 W/초(번개 50~64/41~52보다 낮음). Pandemonius 사용 시 거의 같음 | 계산 | 계산(추정) | CQ64 실측에 의존 | 석궁 원소 선택 |
| F281 | 대곤님: 지금 수준이면 보스는 상대할 만하고 두 번째 빙결 때 처치하면 된다(덫 빌드 플레이 기준). 시뮬레이션상 두 번째 빙결 폭딜까지 약 20~24초, 그동안 빙결 접근(번개 플라스마)이 파편 빙결의 약 3배 누적 | 대곤님(12-16)·계산 | 관찰·계산 | 제공됨 / 계산은 추정 | 석궁 보스 기준 |
| F282 | 플라스마 '추가 공격 시간 2초'는 공격 속도 증가로 함께 줄어든다: (무기 공격 시간 + 2초) ÷ (1 + 공격 속도 증가) | S50(CalcOffence), 1.0 패치노트 | 원문(코드·문구) | 확인됨(PoB 식) | 플라스마 운용 |
| F283 | 석궁 스킬 사용 중 이동 속도 70% 감소(공통 상수) | S50 | 원문(데이터) | 확인됨 | 빙결 접근 운용 |
| F284 | 빙결 기본 지속 4초(PoB 상수 FreezeDuration). 보스 실효 지속은 결빙 달고 3~5.5초 관찰(F241) | S50, F241 | 원문(상수)·관찰 | 보스 실효값 검증 필요(CQ97) | 빙결 창 길이 |
| F285 | 동결의 징표 버프(얼면 피해의 냉기 추가, 20레벨 약 30% + 품질 0.5%/품질, 젬링 품질 +10%), Ice Bite II(얼리면 피해의 30% 냉기 추가, 유니크 상대 지속 50% 증가) | S50 | 원문(데이터) | 확인됨. 플라스마·파편 적용은 버프 문구상 추정 | 빙결 창 증폭 |
| F286 | 볼트 1발 추가 장전 석궁: Varnished(16)·Bleak(62)·Engraved(70, 재장전 0.6초). 합쳐짐 투사체 두 배 15~20%: Esoteric(61)·Extravagant(79) | S50 | 원문(데이터) | 확인됨 | 석궁 베이스 |
| F287 | 젬링 플라스마 투사체 +0.1/품질, 품질 26%(소형 노드 +6%)면 +2.6 — 소수점 처리 미확인. 아이템 품질 상한 50%(1.0) | S50, 1.0 패치노트 | 원문(데이터) | 소수점 처리 검증 필요(CQ99) | 플라스마 상한 |
| F288 | 심층 시뮬레이션: 빙결 버프(+70% 냉기 추가)로 빙결 창 약 ×1.6, 빙결 6초면 볼트 2발 장전으로 +28%, 4초면 손해. 두 번째 빙결까지 누적(W) 맵/피나클: 기본 1,510/1,230 → 버프 2,380/1,940 → +Pandemonius 3,110/3,310 → +6초·2발 4,090/4,480 | 계산 | 계산(추정) | CQ64·CQ80·CQ83·CQ97 의존 | 빙결 접근 플라스마 |
| F289 | 무기 국소 공격 속도는 무기 공격 속도만 바꾸고(Item.lua: AttackRate = 기본 × (1+국소)), 전역 공격 속도는 '무기 시간 + 추가 2초' 전체에 적용 → 플라스마에는 전역 공격 속도가 훨씬 크다(국소 +30% −6%, 전역 +30% −23%) | S50(Item.lua, CalcOffence) | 원문(코드) | 확인됨(PoB 식) | 플라스마 장비 |
| F290 | 빙결 접근 플라스마 치명 어림: 기본 10% 석궁·무기 치명 +60%·전역 +100%(젬링 파란 보조 40% 포함)·Sandstorm 10%p → 약 42%, 보너스 100%면 ×1.4, Maligaro's(250%)면 ×2.0 | 계산·S50·전언 | 계산(추정) | Maligaro's 1.0 문구 검증 필요(CQ93) | 치명 경로 |
| F291 | 보스가 얼지 않은 구간에 서서 2초 넘게 충전하는 원거리 플라스마는 유지하기 어렵다(맞아 죽거나 2초를 못 버틸 가능성이 큼) | 대곤님 2026-12-16 | 전언(사용자 경험) | 제공됨(내용 미검증). 반영: 빙결 사이 원거리 플라스마 운용 폐기 | 석궁 FAP 보스 운용 |
| F292 | PoB 상수: 감전사(Electrocute) 적 지속 5초·한계치 +500% 15초, 속박(Pin) 3초·+500% 13초, 빙결 +500% 14초. 상수가 상태 이상별로 따로 있다 | S50 Data/Misc.lua | 원문(데이터) | 확인됨(기재). 보스 적용·서로 독립인지는 검증 필요(CQ100) | 석궁 FAP 두 번째 고정 창 |
| F293 | Voltaic Grenade 20레벨: 3.27배(번개 80%), 3회 충전·재사용 4초, 신관 2.5초, 감전사 누적 340% 증폭, 폭발 후 6초간 모든 번개 명중이 감전사 누적에 기여. 이동 중 사용 가능 | S50 act_str/act_dex | 원문(데이터) | 확인됨(기재) | 석궁 FAP |
| F294 | Elemental Focus 보조: 원소 상태 이상을 걸 수 없음. PoB는 빙결·감전사에 같은 EnemyAilmentThreshold를 적용 → 플라스마에 끼우면 감전사 누적이 막힐 가능성 | S50 sup_int.lua·CalcOffence.lua | 원문(데이터)+추정 | 검증 필요(CQ101) | 석궁 FAP 보조 |
| F295 | 서서 버티지 않아도 되는 석궁 수단: Hailstorm(자동 누적 최대 50발×2.28배, 한 번에 발사, 빙결 누적 157%), Artillery Ballista 토템(12초, 4발×0.52배, 속박 누적 600%), Siege Ballista 토템(3발×0.87+폭발 1.74배), Projected Mirage(정신력 60, 구르면 6초간 끼운 투사체 공격을 대신 사용, 피해 30% 감소) | S50 | 원문(데이터) | 확인됨(기재). 단일 보스 명중 수·플라스마 장착 가능 여부 검증 필요(CQ102) | 석궁 FAP 빈 구간 |
| F296 | 「빙결 접근 플라스마」 불채택: 빙결 사이 약 14초를 피하기만 하는 운용은 받아들일 수 없다. 설계 뒤 검수 기준 = 보스가 풀려 있는 동안에도 주력 피해가 계속 들어가는가(설계 출발 조건으로 쓰지 않는다: 대곤님 지적 "빌드를 먼저 설계하고 조건이 안 맞으면 폐기") | 대곤님 2026-12-16 | 사용자 결정 | 확정(사용자 결정) | 석궁 검수 기준 |
| F297 | 유탄 20레벨: 폭발 8.78배(3회·5초·신관 3초·기폭기 유형·티어 1), 집속 본체 4.9+소형 18×2.86(10초·티어 13), 가스 기폭 폭발 7.35(6회·3초·티어 5), 기름 4.08(노출 −30·티어 9), 섬광 4.08(티어 3) | S50 | 원문(데이터) | 확인됨(기재) | 석궁 유탄·박격포 |
| F298 | 열: 신속한 사격 최대 열 45, 폭발·집속 유탄은 열 5 소모 시 피해의 50%를 화염으로 추가. Danger Close(트리) +15% | S50 | 원문(데이터) | 확인됨(기재). 볼트당 생성량 검증 필요(CQ105) | 석궁 유탄·박격포 |
| F299 | Mortar Cannon: 끼운 유탄을 토템이 사용, 피해 −50%·공격 속도 −50%·재사용 회복 +200%, 12초, 한도 1, 티어 11 | S50 | 원문(데이터) | 확인됨(기재). 동작 검증 필요(CQ104) | 석궁 유탄·박격포 |
| F300 | 트리 유탄 노드: Cluster Bombs(유탄 투사체 +1·신관 +50%), Repeating Explosives(15% 재폭발), Grenadier(재사용 +1회), Volatile Grenades(신관 −25%). 용병 시작점에서 12~17칸 | S50 TreeData 1_0 | 원문(데이터) | 확인됨(기재) | 석궁 유탄·박격포 |
| F301 | 유탄 전용 보조: Adhesive II(멈춘 0.5초당 10%, 최대 40%), Planned Fuse(기폭 전용·40%·한도 4), Long Fuse II(35%·신관 +70%), Payload(50% 재폭발·재사용 −70%), Fire Attunement(화염 25% 추가, 티어 1) | S50 | 원문(데이터) | 확인됨(기재). 중첩 검증 필요(CQ106) | 석궁 유탄·박격포 |
| F302 | 택티션: Cannons, Ready!(토템 +1·토템 스킬 속도 30% 증폭·내가 공격 투사체를 쏠 때만 토템 사용), Right Where We Want Them(투사체 피해가 속박 누적·속박된 적 행동 불가), A Solid Plan(지속 버프 예약 50% 감소) | S50 | 원문(데이터) | 확인됨(기재) | 석궁 유탄·박격포 |
| F303 | 유탄·박격포 엔진 모델: 전직 없음 27~43 W/초(보조 전), 보조 ×3.98 후 택티션 156~256·데드아이 151~238·위치헌터 146~230·젬링 130~206·인필트레이터 126~198. Cluster Bombs·열 없으면 11.7 | crossbow-1.0/grenade/engine.py | 계산(추정) | **무효**: Cluster Bombs ×2 전제가 F305로 깨짐. 정정: 택티션 78~128·위치헌터 73~115·젬링 65~103·인필트레이터 63~99·데드아이 50~79 | 석궁 유탄·박격포 |
| F304 | 이번에 새로 읽은 석궁 스킬: Ice Shards(위해 요소, 16발·무장 후 최대 +400%), Requiem(9.36배·4배속·12초, 무기 부여 스킬), Shockburst(감전 대상 추가 파동), Siege/Artillery Ballista 토템, Projected Mirage | S50 | 원문(데이터) | 확인됨(기재) | 석궁 후보 |
| F305 | 1.0 패치노트 석궁: 유탄은 석궁에서 발사되는 유탄 한 발마다 재사용 1회를 소모하고 추가 유탄은 연속 발사(barrage). 재사용 투자 수단과 유탄 재사용을 회복하는 예약 스킬 신설. Mortar Cannon 재사용 = 끼운 유탄의 재사용, 12초, 기본 한도 2였던 버그 수정, 재사용 회복 스탯 미작동 버그 수정. 폭발·집속 유탄 열 소모 15→5. 신속한 사격 과열 없음. Long Fuse 조기 기폭 가능. Adhesive II 정지 1초당 10% 최대 40%. 가스 유탄 20레벨 재사용 6회. 양손 무기 피해 1.4→1.3배, 석궁 공격 속도 대부분 1.55 | 저장소 코퍼스 patch_1_0_0_delta.json(공식 패치노트 post/683) | 원문 | 확인됨(기재). CQ103 해소: 두 발이어도 재사용을 두 번 쓴다 | 석궁 유탄 |
| F306 | 태풍 파열 폭발: 패치노트 267~632%(9~20레벨) ↔ PoB·poe2db 레벨표 20레벨 347%(11레벨 186%). 나머지 석궁 수치 변경(Artillery·Siege Ballista·가스 유탄·Incendiary)은 데이터와 일치 | 패치노트·S50·S53 | 원문·툴팁 | 불일치 기록. 게임 데이터 값 사용, 검증 필요(CQ117) | 석궁 v3 |
| F307 | 공성 폭포: 착탄 145%·폭발 543%(20레벨), 폭발 반경 0.8m, 4m 안 모든 적에 볼트, 고정된 적 100% 증폭, 품질 최대 +40% 추가, 탄창 1발·재장전 30% 느림, 티어 13, "투사체 수 증가 미적용" 유형. 1.0 변경 없음 | S50·S53 | 툴팁·데이터 | 확인됨(기재) | 석궁 v3 |
| F308 | 토템 등 내 스킬을 대신 쓰는 오브젝트는 내 스킬의 재사용을 쓰고, 토템 스킬 비용은 내가 낸다 | 패치노트 skill-changes | 원문 | 확인됨 | 석궁 토템 |
| F309 | 방어구 감소 = A/(A+10×피해). 피나클(82레벨) 방어구 5081 → 피해 1,000이면 34%, 8,000이면 6%, 15,000이면 3% 감소. 피나클 원소 저항 기본 50 | S50 Data.lua·ConfigOptions | 데이터 | 확인됨(PoB 공식). 게임 일치는 검증 필요 | 석궁 v3 |
| F310 | 석궁 v3 비교 모델(보조 포함 W/초, 피나클): 공성 폭포 고정 사슬 위치헌터 40~61·택티션 35~53, 신속한 사격 데드아이 23~54, 파편+빙결 25~45, 플라스마 데드아이 17~59 | crossbow-1.0/v3/model.py | 계산(추정) | 모델. 고정 비율 U·지연 착탄 명중률에 민감(빌드 문서 민감도 표). CQ111~CQ116 |
| F311 | 약점 노출(Open Weakness): PoB 상수 OpenWeaknessHealthPercentage 45, 고유 피해 보너스 20, 최대 6개. 아마존 Predatory Instinct 25% 증폭·In for the Kill 기술 속도 40% 증가는 이 조건에 의존 | S50 Misc.lua·ModCache | 데이터 | 발동 조건 확인 불가 | 석궁 전직 |
| F312 | 보스 상대로 공성 폭포는 안 좋다(0.x 경험). 보스 고정(빙결·속박·감전사)은 시간이 너무 짧다 | 대곤님 2026-12-16 | 전언(플레이 경험) | 제공됨(내용 미검증). 결정 아님 — 검증 대상(CQ111·CQ112). 덫 빌드 관찰(빙결 3~5.5초/약 15초)과 함께 민감도로 반영 | 석궁 v3 |
| F313 | 1.0 출혈: 완화 전 물리 명중의 초당 30%, 몬스터 8초. 트리·Bleed I~IV·보석·룬·여러 고유의 출혈 확률 제거. PoB 기본 출혈 중첩 1개, 이동/악화 시 100% 추가 | 패치노트·S50 | 원문·데이터 | 확인됨(기재). 중첩 규칙은 게임 미확인(CQ123) | 석궁 출혈 |
| F314 | 피의 결정(Haemocrystals): 출혈 대상 명중 시 0.5초마다 4발(+2 악화), 발당 남은 예상 출혈 피해의 8%(고정 물리), 출혈 소모 안 함(1.0), 반경 1.5m, 티어 2 | 패치노트·S54 | 원문·툴팁 | 확인됨(기재). 보스 명중 비율 CQ118 | 석궁 출혈 |
| F315 | 피의 서약(Blood Sacrifice): 생명력 25% 희생, 8초+희생 100당 1초, 공격 명중 항상 출혈, 주변 적 부패 혈액. 출처 Viper's Pledge(단검, Lv39, 10레벨 부여) | S54 | 툴팁 | 확인됨(기재). 무기 세트 교체 뒤 유지 CQ120 | 석궁 출혈 |
| F316 | 에미란의 앞치마(1.0): 회피·보호막 100~150%, 생명력 50~60, 단두대 1레벨, "출혈 항상 악화" 유지 | 패치노트·S54 | 원문·툴팁 | 확인됨(기재) | 석궁 출혈 |
| F317 | 파편 탄환 조각은 병합(Merge) 가능 — Incendiary 패치노트 "한 명중 안의 조각 수"와 같은 개념 | S54·패치노트 | 툴팁·원문 | 확인됨(기재). 근접 시 10발 병합 여부 검증 필요 | 석궁 출혈 |
| F318 | 출혈 빌드 모델(보조 포함, 트리 제외): 앞치마 O 66~240(결정 명중 10~100%), 25%에서 95, 보수 69 / 앞치마 X 38~97 | crossbow-1.0/v3/bleed.py | 계산(추정) | 모델. CQ118~CQ125 | 석궁 출혈 |
| F319 | 석궁 출혈 빌드(피의 결정) 불채택 | 대곤님 2026-12-16 | 사용자 결정 | 확정(사용자 결정) | 석궁 출혈 |
| F320 | 예고(미적용): 새 보조 Scattered Fragments — 파편이 훨씬 넓게 퍼져 파편 덫+동결의 덫 콤보 맵핑 개선 | S55 | 전언(GGG 인용 기사) | 예고. 수치·적용 시점 미정 | 쉐도우 덫 맵핑 |
| F321 | 예고(미적용): 다중 덫 재작업 — 한 번에 덫 3개, 덫마다 재사용을 쓰지 않고 최대 재사용 횟수 −1. 가운데는 목표 지점, 나머지는 좌우로 같은 몬스터를 맞히지 않을 만큼 떨어짐 | S55 | 전언(GGG 인용 기사) | 예고 | 쉐도우 덫 맵핑·보스 |
| F322 | 예고(미적용): 재무장된 덫은 기폭 대기열에서 빠져 더 빨리 터짐 / 기폭은 목표 지점 주변 덫만 대상 / 화염 덫의 집속 덫 폭탄 기폭 지연 제거 / 뇌진탕 덫이 점화된 적에게 화염구(불타는 땅) / 독 덫 폭발에 인화성 크기 / 전기 꿰뚫기 소모 시 Arc 투사체 | S55 | 전언(GGG 인용 기사) | 예고. "끝나는 대로 며칠에 걸쳐 배포" | 쉐도우 덫 |
| F323 | 대곤님 착용 대혼란(The Pandemonius)이 주는 얼음의 심장(Heart of Ice) 17레벨: 존재감 안 적 빙결 한계치 18% 감소, 냉기 피해 2309~3464를 준 것처럼 냉각. poe2db 17레벨 값과 일치. 18레벨이면 19%(+1%p) | 대곤님 게임 툴팁 전사 2026-12-16 + poe2db | 제공됨(툴팁 전사) + 툴팁 | 확인됨(값 일치). Cold Mastery 가치 낮음 | 쉐도우 덫 장비 |
| F324 | 대혼란(얼음의 심장) 착용 체감: 가까이 오는 몹이 모두 슬로우모션처럼 느려져 덫 던질 시간이 충분하다. 보스도 가까이서 싸우면 느려져 상대하기 편하다. 가장 까다롭던 빠른 몹 문제가 해소됐다 | 대곤님 플레이 2026-12-16 | 관찰(사용자) | 제공됨. 반영: 근접 운용이면 빙결 한계치 감소도 보스에 적용, 감속 강화(Slow Potency) 가치 상승 | 쉐도우 덫 장비 |
| F325 | 1.0.0c: 근접·투사체 어느 쪽도 아닌 공격에 근접 전투·원거리 사격·원소 융합(Elemental Confluence) 보조 피해 보너스가 적용되지 않던 버그 수정 | S56 | 원문 | 확인됨(기재). 뇌진탕 덫이 이 경우였는지는 검증 필요 | 쉐도우 뇌진탕 보조 |
| F326 | 1.0.0c: 연막이 피해를 주어 적을 처치하면 연막 재사용 대기시간이 초기화될 수 있던 버그 수정, 연막의 처치·피해 상태 이상 금지 임시 조치 해제 | S56 | 원문 | 확인됨(기재) | 쉐도우 연막 |
| F327 | 1.0.0c: 무도 무기용 에센스 일부를 덫(무기)에 쓸 수 없던 버그 수정 / 예고된 덫 변경(F320~F322)은 1.0.0c에 없음 | S56 | 원문 | 확인됨(기재) | 쉐도우 덫 장비 |
| F328 | 성장 폭발(가속된 성장·가속된 성장 상위 단계(Malignant Growth)가 발동하는 스킬)의 스킬 유형에 식물이 없다(주문·명중·범위·물리) | S57 | 게임 데이터 | 확인됨(데이터). 게임 적용 CQ126 | 식물 오라클 |
| F329 | 가속된 성장·가속된 성장 상위 단계(Malignant Growth)는 같은 젬 계열(AcceleratedGrowth). 격변 I·지각 격변·카옴의 광기도 같은 계열(Fissures) | S57 | 게임 데이터 | 확인됨(데이터) | 식물 오라클 보조 |
| F330 | 야생쇄도 진언: 폭풍·식물 주문 피해 50% 증폭, 비용 50% 감폭, 지속시간 75% 감폭 | S24·S58 | 원문 | 확인됨 | 식물 오라클 |
| F331 | 몸부림치는 덩굴 20레벨 151~226, 과성장 덩굴 50% 증폭·50% 큼, 시전 시간의 50%마다 자람, 대상마다 0.5초에 1번 | S57·S58 | 원문 | 확인됨 | 식물 오라클 |
| F332 | 얽어매기 20레벨 균열 111~167, 덩굴 29~43, 덩굴 1개 감속 15%, 대상당 덩굴 3(과성장 +3), 균열 상한 4~8 | S57·S58 | 원문 | 확인됨 | 식물 오라클 |
| F333 | 카옴의 광기 균열 +3(피해·스킬 속도 20% 감폭, 범위 30% 감폭), 격변 I +1(20%·20%), 지각 격변 +2(40%·20%) | S57 | 게임 데이터 | 확인됨(데이터) | 식물 오라클 보조 |
| F334 | 맹독성 영역: 장판 안에서 사용한 식물 스킬은 과성장. 활·창·석궁 필요, 재사용 11초, 장판 8초·3m. 13레벨 젬 민첩 요구 92(PoB 요구치 공식 계산) | 패치노트·S57·S58 | 원문·계산 | 확인됨(기재). 92는 계산 | 식물 오라클 갈래 |
| F335 | 오라클 전용 노드(보이지 않는 길 필요): 태풍의 위세(최근 스킬 발동 시 피해 50% 증가), 밤의 이빨(주문 12% 추가 카오스), 치명적인 가시(물리 35%), 최초의 존재들 앞에 고개를 숙여라(모든 피해 종류 30%), 전우애(피해 30%) | S24·S57 | 원문 | 확인됨 | 식물 오라클 트리 |
| F336 | 운명 정렬: 환영이 첫 유효 무기 세트의 주문을 시전, 다음 같은 주문 30% 증폭. 20레벨 간격 9.15초, 시전 가능한 주문 1개당 빈도 25% 증폭 | S58 | 툴팁 | 확인됨(기재). 정신력 예약 확인 불가 | 식물 오라클 |
| F337 | 자연의 집정관: 식물 25% 증폭, 100% 즉시 과성장, 지속시간 200% 증폭, 상한 +2. 지팡이 합금(Runebinder's Alloy) 접사로 과성장 시 25~50% 획득 | S58 | 툴팁(키워드 페이지) | 확인됨(기재). 합금 입수 CQ135 | 식물 오라클 장비 |
| F338 | 실천적 마법 II·갈라지는 균열·출혈 I~III·중독 I~III 등은 1.0에서 얻을 수 없다 | 1.0 패치노트 | 원문 | 확인됨 | 보조 젬 공통 |
| F339 | 1.0: 몸부림치는 덩굴이 주변 대상을 고정하는 간격이 시전 속도 보정을 따른다 | 1.0 패치노트 | 원문 | 확인됨(기재). 보스 명중 빈도에 그대로 곱해지는지는 CQ138 | 식물 오라클 트리 개정 1 |
| F340 | 같은 피해 지수 비교: 비치명 개정 1 30.59, 1차안 17.19, 치명타판(Forced Outcome, 장비 주문 치명 +60%) 30.95 | passive-tree-1.0/fair_pcst.py·sweep_nc.py·compare_crit.py | 계산(추정) | 판단 모델 | 식물 오라클 |
| F341 | Forced Outcome 필연적 치명타: 빗나간 치명타 1번마다 치명타 피해 보너스 50% 감소(합산), 모든 명중은 치명타 취급 | 1.0 패치노트·S57(CalcOffence) | 원문·코드 | 확인됨 | 식물 오라클(비교) |
| F342 | 치명타 시 시전: 정신력 100 예약, 치명타 1번에 몬스터 위세 1당 에너지 1, 20레벨 에너지 획득 57% 증가, 최대 에너지 = 담긴 주문 시전 시간 10ms당 1, 발동 주문 피해 20% 감폭 | S57 | 게임 데이터 | 확인됨(데이터) | 식물 오라클 치명타판 |
| F343 | 1.0: 장갑에 치명 확률 접사가 붙고 장갑 치명 피해 접사는 삭제. 근접·원거리 무기 치명 확률은 국소 57~66%. 치명 피해 보너스는 모든 주얼에 붙음 | 1.0 패치노트 | 원문 | 확인됨 | 치명 장비 공통 |
| F344 | 초치명타: 패치노트 "치명타 피해 보너스 75% 증가" 대 PoB 데이터 "기본 보너스 +75·치명 확률 20% 감폭" | 1.0 패치노트·S57 | 원문·데이터 | 충돌. CQ142 | 치명 보조 공통 |
| F345 | 같은 피해 지수: 식물 치명타판(장비 주문 치명 +90%, Forced Outcome) 42.5 대 비치명판 개정 1 30.6 → 1.39배 | passive-tree-1.0/sweep_crit.py·compare_crit.py | 계산(추정) | 판단 모델 | 식물 오라클 치명타판 |
| F346 | 1.0 "치명 확률 증가"(전역) 접사: 장갑·투구·목걸이, 최고 등급 30~34%(5단계 10~14/15~19/20~24/25~29/30~34). 전역이라 주문에도 적용 | PoB-PoE2 ModItem.lua CriticalStrikeChance1~5 | 게임 데이터 | 확인됨(데이터) | 식물 오라클 치명타판 장비 |
| F347 | Malignant Growth(가속된 성장 계열 2단계, SupportGemExplosiveGrowthTwo)의 한국어 이름: poe2db 한국어 페이지에도 영문으로만 표시. 사용자는 게임에서 "가속된 성장"으로 본다고 전함. 문서 표기는 "가속된 성장 상위 단계(Malignant Growth)"로 통일 | 사용자(2026-12-18)·poe2db | 제공됨(내용 미검증) | 게임 표기 확인 필요 | 식물 오라클 보조 |
| F248 | 데드아이 Endless Munitions: 투사체 +1 | S50 | 원문(데이터) | 확인됨. 플라스마 2발 동시 명중 검증 필요(CQ83) | 석궁 데드아이안 |
| F249 | 비상 재장전(티어 11): 전 탄약 즉시 재장전, 6초 탄약 피해 31% 증폭(20레벨), 쿨다운 45초 | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 보스 폭딜 창 |
| F250 | 파편 청소부(티어 8, 정신력 30): 빙결·감전·점화·완전 파괴 소모 시 재장전 + 유탄 1회 회복 + 3초 볼트 무소모, 간격 약 6초 | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 루프 |
| F251 | 폭발 유탄 20레벨 8.78배·3회/5초. 석궁 베이스 고유 옵션: 유탄 투사체 +1, 레인 투사체 +1, 합쳐짐 스킬 투사체 두 배 15~20%, 볼트 1발 추가 장전, 쿨다운 15~25% | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 무기 선택 |
| F252 | 마스터 앳 암즈 폭풍(눈 덮인 봉우리의 폭풍): 근접 무기를 던져 생성(석궁 불가). 닿은 투사체 복제 + 비행 끝 얼음 폭발 3.26배(던진 무기 피해 기준). 10회 맞으면 소멸, 지속 10초, 쿨다운 6초. Avalanche: 투사체로 부수면 Icy Slam. Myriad Flurry: 폭풍 3개·복제 없음 | S50 | 원문(데이터) | 확인됨(데이터). 복제본 피해·세트 교체 후 유지 검증 필요(CQ87) | 석궁 MaA 폭풍 플라스마 |
| F253 | 태풍 파열 볼트(티어 11): 1회 볼트 3개, 탄창 5회, 최대 30개 박힘, 폭발 3.47배·반경 약 0.8m, 착탄 반경 3.5m, 광선·기폭 스킬로 폭발(기폭 스킬이면 30% 증폭) | S50 | 원문(데이터) | 확인됨(데이터). 보스 주변 명중 개수 검증 필요(CQ88) | 석궁 번개 |
| F254 | 우박폭풍 탄환(티어 11): 장전된 볼트(20레벨 최대 50발) 일제 발사, 1발 2.28배, 냉기 80%, 빙결 축적 157% 증폭, 자동 조금씩 장전(재장전 속도 150%) | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 냉기 보조 |
| F255 | 공성 폭포(티어 13): 착탄 1.45배 + 폭발 5.43배, 고정된 적 100% 증폭, 단일 보스엔 1발 | S50 | 원문(데이터) | 확인됨(데이터). 빙결의 '고정' 포함 여부 검증 필요 | 석궁 물리 |
| F256 | 고속 탄환(티어 3) 4.64배 / 완전 파괴 대상 5.8배 + Riven Armour(완전 파괴 유지 동안). 방어구 관통 탄환(티어 1) 0.91배·공격 속도 325% 증가형 연사 | S50 | 원문(데이터) | 확인됨(데이터). Riven 배율 수치 없음(CQ89) | 석궁 물리 |
| F257 | 신속한 사격(티어 5) 0.94배·공격 속도 450% 증가형·탄창 100발·열기. 소이 사격·유탄이 열기 소모 시 점화 효과 100% 증폭·피해 50% 화염 추가 | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 화염 |
| F258 | 가스 유탄 1.63배 + 구름, 기폭 시 7.35배 화염 폭발, 6회/3초. 박격포 대포: 유탄 토템, 쿨다운 회복 200%, 피해 50% 감소 | S50 | 원문(데이터) | 확인됨(데이터) | 석궁 유탄 |
| F328 | 1.0 목걸이 성유: Bond of the Owl 조합이 0.5와 같음(Guilt→Ire→Despair, PoB 0.5 트리 데이터). 고유 목걸이(대혼란)에 성유 작업 가능 | 사용자 게임 확인(2026-12-17) | 관찰 | 확인됨(사용자 관찰). Sigil of Ice 조합(0.5: Suffering→Disgust→Guilt)은 1.0 미확인 | 쉐도우 목걸이 |
| F348 | 화살침 덫(Dart Traps, 전직 자동 발동)이 보스의 꿰뚫기를 같이 추출해 동결의 덫이 Ice Fragments를 덜 만든다 | 사용자 게임 관찰(2026-12-19) | 관찰 | 확인됨(사용자 관찰) | 쉐도우 보스 엔진 |
| F349 | Dart Traps 스킬 유형 Attack·Hit·Projectile·Triggered. Impale 보조(Attack AND Hit 필요): 명중 시 꿰뚫기 1회, 추출 불가 → 화살침 덫에 장착 가능 | PoB dev ea2dafd other.lua·sup_dex.lua | 툴팁(데이터) | 확인됨(데이터). 게임 내 장착·효과 검증 필요 | 쉐도우 보조 |
| F350 | 화살침 덫에 Impale 보조 장착 후 보스 꿰뚫기가 금방 20에 도달, 동결의 덫을 더 자주 쓰게 됨(F348 문제 해소, F349 효과 확인) | 사용자 게임 관찰(2026-12-19) | 관찰 | 확인됨(사용자 관찰) | 쉐도우 보스 엔진 |
| F351 | 트리에서 빙결 축적을 낮추자 빙결이 늦어지고 체감 딜도 낮아짐. G2에서는 언 일반 몹이 뇌진탕 한 방에 터지는데, 축적을 낮추면 한 방에 안 터지는 몹이 생김. 사용자 판단: G2가 더 셈(PoB 한 방 비교는 G3 +20%였으나 빙결 여부·속도 미반영) | 사용자 게임 관찰(2026-12-19) | 관찰 | 확인됨(사용자 관찰). 원인은 추정(완전히 얼지 않은 몹에 Icy Blast·반전·얇은 얼음 미적용) | 쉐도우 트리 |
| F352 | 동결의 덫 2차 폭발 수: 젬 레벨 1→6, 9→7, 17→8, 25→9, 33→10 (freezing_trap_number_of_secondary_explosions) | PoB dev 2e216b1 act_int.lua | 툴팁(데이터) | 확인됨(데이터). 게임 툴팁 대조 필요 | 쉐도우 동결의 덫 |
| F353 | 파편 덫 명중당 꿰뚫기 횟수: 1→3, 9→4, 16→5, 25→6, 33→7 (inflict_impale_X_times_on_hit). 뇌진탕·화살침은 레벨별 개수 변화 없음 | PoB dev 2e216b1 other.lua | 툴팁(데이터) | 확인됨(데이터) | 쉐도우 덫 |
| F354 | PoB 실장비 빌드(젬 20 가정)에서 동결의 덫·파편 덫 24레벨(8폭발·5꿰뚫기), 뇌진탕 25(Dialla 포함) → 동결의 덫 +1레벨이면 25 기준점 | PoB 계산(2026-12-20) | 관찰 | 추정(실제 젬 레벨 미확인) | 쉐도우 보조 |
| F355 | 다른 무기 세트에 연결된 스킬을 쓰면 무기가 즉시 자동 교체됨 | 사용자 게임 관찰(2026-12-20) | 관찰 | 확인됨(사용자 관찰) | 무기 세트 운용 |
| F356 | Wave of Frost(육척봉): 빙결 직전(Primed) 적 즉시 빙결. Primed 기준 일반 40%·마법 50%·희귀 60%·고유 70% 빙결 축적 | poe2db Wave_of_Frost, Keywords | 위키 | 확인됨(기재) | 쉐도우 보스 빙결 보조 후보 |
| F357 | 1.0 동결 소모 횟수: 희귀 2회, 고유 3회(가이드 기재). 얼음의 리듬을 목걸이 성유로 쓰는 구성이 추천됨 | S59 | 전언 | 제공됨(내용 미검증). 패치노트 원문 대조 필요 | 쉐도우 성유 |
| F358 | PoB 1.0 동결의 징표에는 "빙결 직전 적 빙결" 효과가 없음(0.4 가이드의 서술은 구버전). 빙결 직전 즉시 빙결은 Wave of Frost에 있음 | PoB dev 2e216b1 act_int.lua | 툴팁(데이터) | 확인됨(데이터) | 쉐도우 보스 빙결 |
| F359 | 빙결 축적 상향 수단(PoB 1.0 dev 2e216b1 전수): 트리 Hoarfrost(파편 스킬 빙결 축적 25%·투사체 +3, 8점), Inescapable Cold(40%·지속 20%, 8점), The Howling Primate(오라 강도 10%·지능 10, 3점), Bolstering Presence(오라 12%, 10점), Perpetual Freeze(20%, 10점). 고유: Vestige of Darkness(투구, 물리 명중 피해도 빙결 축적에 기여), Grip of Winter(40~50%), Call of the Brotherhood(반지 20~30%). 희귀 장비 빙결 축적 접미어는 완드·지팡이 전용, 주얼 12~18%. 보조: Freeze, Tul's Stillness | PoB 데이터 | 툴팁(데이터) | 확인됨(데이터). 실효는 검증 필요 | 쉐도우 빙결 |
| F360 | Winter's Bite(영상 표기 '겨울의 추위')의 최초 일격 빙결: 보스 생명이 95% 이상인 동안 칼날 선해(Ethereal Knives) 명중마다 보스가 계속 얼어 있음. 작성자는 '피통 95% 이상일 때 때리는 모든 타격은 항상 동결'로 설명 | S60 | 관찰(영상 자막 기반, 화면 미확인) | 추정. 적용 범위가 '이 무기 명중'인지 '모든 명중'인지 미확인 | CQ47 |
| F361 | Winter's Bite가 1.0 거래소에서 거래됨: 작성자가 라이브 방송 공개 뒤 시세가 올랐다고 언급 | S60 | 전언 | 추정. F165(드롭 불가 표시)와 충돌 — 거래 가능하면 기존 보유분 또는 드롭 허용 | CQ52 |
| F362 | 집속 덫(Cluster Trap) 재사용 대기 8초, 투사체 수가 많음(작성자 구성: 다중 덫·재무장 보조) | S60 | 전언 | F026과 일치(재사용 8초) | 참고 |
| F363 | 노출 기본 효과: 총 원소 저항 -30%, 4초. 노출 효과는 마법 몬스터 15%, 희귀 30%, 고유 50% 감소. Cold Exposure 보조: '보조 대상 스킬이 동결 유발 시 8초 동안 노출 유발'(8초는 일부 가려진 글자 판독). 보스에게는 -15% | 대곤님 게임 툴팁 사진(2026-12-23) | 툴팁(이미지 판독) | Pandemonius 반전과 적용 순서 미확인(CQ27) | 쉐도우 동결의 덫 보조 |
| F364 | 비상계획(Contingency Plan): 버프 중 덫을 더 던짐(투척당 +1개 시도), 최대 활성 덫 +4, 덫 재사용 회복 속도 부여(18레벨 +32%, 20레벨 +40%), 기본 지속 6초, 버프 중 자체 재사용 대기 회복 안 됨, 던진 덫마다 재사용 횟수 소모 | PoB 1.0 데이터 | 데이터 | 영상(S61)은 '18초 동안 1.6배 피해'라 말함 → 데이터상 피해 배율은 없음, 1.6배는 회복 속도일 가능성(추정) | 쉐도우 보스 동결 구간 |
| F365 | S61 작성자 운용: 파편 덫 6개 선설치 → 보스가 밟으면 비상계획 → 1초마다 투척, 첫 비상계획 끝나기 전 두 번째 사용 → 최대 10개 유지. 덫 무기 4초 100% 재무장으로 덫이 계속 다시 발동. 말리가로의 작업장으로 꿰뚫기가 '영체 꿰뚫기'(자동 자막 표기)가 되어 보스 3초 행동 불가 후 기절, 군주의 미궁(화살침 덫)이 자동 추출 | S61 | 전언(자막) | 화면 미확인. 말리가로 신경독소는 F197(동결 축적 차단 관찰)과 충돌 가능 | 참고 |
| F366 | 명중 시 먼저 인화성(Flammability)이 걸리고, 그 강도(%)가 곧 점화 확률. 인화성은 명중마다 쌓이며(70%+70%=140%) 각 8초 유지. 비명중 화염 피해는 인화성 50% 미만이면 점화 불가, 50% 이상이면 확정 | S62 | 전언(자막) | 0.5.5 기준. 1.0에서 바뀌지 않을 것이라는 작성자 의견 | 쉐도우 점화 뇌진탕 |
| F367 | 인화성 강도: 적 원소 상태 이상 한계치의 5%에 해당하는 화염 피해당 1%. 기준 피해는 적 저항·받는 피해 증가 등 적용 전(관통·반대로 간주·노출 무관). 패시브의 상태 이상 확률 증가는 인화성 강도에 포함되나, 상태 이상 강도 증폭은 미포함 | S62 | 전언(자막) | 점화 피해 자체에도 관통은 적용 안 됨(지속 피해) | 쉐도우 점화 뇌진탕 |
| F368 | 16티어 노란 희귀 기본 원소 상태 이상 한계치 27,796. 지도·환영·격노 소·몬스터 속성으로 +320%면 116,743 → 한 방 점화(인화성 50%↑)에 순수 한 방 화염 피해 약 30만 필요 | S62 | 전언(자막) | 보스 한계치는 언급 없음 | 쉐도우 점화 뇌진탕 |
| F369 | 점화: 초당 화염 피해의 20%, 기본 4초(0.5.5). 가장 강한 점화 하나만 피해. 1.0 기본 지속 5초는 별도 자료 | S62 | 전언(자막) | 1.0 수치는 패치노트로 재확인 필요 | 참고 |
| F370 | 다중 덫(Multitrap) 보조: 피해 20% 감소(대곤님 게임 확인, 2026-12-24). 실사용 시 덫 3개가 동시에 생각보다 넓게 떨어짐, 동결 덫에 써도 범위가 나쁘지 않고 보스를 더 빨리 얼림 | 대곤님 게임 확인 | 관찰 | PoB 데이터(0.23 기반)는 덫 +1·30% 감소로 다름 → 게임 값 우선. 3개 투척 원인 미확인 | 쉐도우 동결의 덫 보조 |
| F371 | 1.0.1 뇌진탕 덫에 투사체 태그가 추가됨 | 대곤님 게임 확인(2026-12-24) | 관찰 | 포화는 재사용 대기시간 제외 조건으로 여전히 불가 추정, 튕겨 쏘기 등은 검토 가능 | 쉐도우 점화 뇌진탕 |
| F372 | 폭발이 겹치면 피해가 곱으로 커짐. 1.0 출시 때부터 그랬음 | 대곤님 게임 경험(2026-12-24) | 관찰 | 겹친 개수별 정확한 배율은 미확인 | 쉐도우 점화 뇌진탕 |
| F373 | 같은 근원에서 동시에 나간 투사체는 따로 언급이 없으면 한 대상에게 하나만 명중. 관통·갈래·연쇄·지형 연쇄로도 같은 대상에게 다시 명중하지 않음(돌아옴만 예외) | S63 | 전언(자막) | 0.5.5 기준 | 쉐도우 점화 뇌진탕 |
| F374 | 샷건: 투사체 명중은 한 번이지만, 투사체가 만드는 폭발·범위 피해는 겹치는 곳에 있으면 모두 들어감. 가스 화살 예시: 추가 투사체 100%당 피해 약 2배. 범위 스킬 3개 겹침(연속 주문 30% 감소)이면 0.7×3=2.1배 → 겹친 개수에 비례(합산)하는 방식 | S63 | 전언(자막) | 대곤님 "곱으로 커진다"와 일치(개수×타격당 피해). 개수보다 빠르게 커지는 증폭은 영상에 없음 | 쉐도우 점화 뇌진탕 |
| F375 | 포화는 6초 동안 스킬을 쓰지 않으면 추가 투사체 6개를 무작위 방향으로 발사, 지형 연쇄(튕겨 쏘기)로 무작위 방향을 대상에게 모음(기름포화 예시) | S63 | 전언(자막) | 데이터상 포화는 재사용 대기시간 스킬 불가 → 뇌진탕 덫 적용 여부 검증 필요 | 참고 |
| F376 | 뇌진탕 덫 투사체는 처음 맞은 몹 위치에서 바깥쪽으로 일직선으로 날아가며 바닥에 떨어지지 않음 | 사용자 실사용 12/24 | 관찰 | 단일 보스에게 투사체가 빗나가는 원인 후보 | 확인됨(사용자) |
| F377 | 튕겨 쏘기 II는 뇌진탕 투사체에 효과 없음(지형에 떨어지지 않음) | 사용자 실사용 12/24 | 관찰 | F376과 연결 | 확인됨(사용자) |
| F378 | 새로운 활력(Second Wind) II: 덫 재사용 횟수 2배, 재사용 회복 40% 최종 감소. 실사용 시 회복이 너무 느림 | PoB dev 12/24 + 사용자 12/24 | 툴팁(데이터)·관찰 | 회복 +67% 이상 보충 시 재검토 | 확인됨 |
| F379 | 고철 수집가(Scrap Collector): 스피릿 30, 덫·수류탄 폭발 시 고철 잔해(초과 확률), 4개 → 병기 1, 최대 병기 1(+품질). 보스전에서는 효과 없음 | PoB dev 12/24 + 사용자 12/24 | 데이터·관찰 | | 확인됨 |
| F380 | 뇌진탕 덫 품질 = 효과 범위 0~20% 증가(재사용 횟수 아님). 투사체: 공격 피해 배율, 물리 100% 화염 전환, 3개, 점화 지대 1.5m 4초 | 사용자 툴팁 12/24 + PoB dev 12/24 | 툴팁 | 이전 '품질=+1회'는 폐기 | 확인됨 |
| F381 | 불난 집 부채질(Fan The Flames) I/II는 뇌진탕 덫에 끼워짐(바람 태그) | PoB dev 12/24 + 사용자 사용 중 | 데이터·관찰 | | 확인됨 |
| F382 | 1.0.1 실서버 트리 = PoB-PoE2 dev TreeData/1_0(12/24). 프로스페로의 계약(9609)은 은신 매복 전용(발동 순서별 행운), 폭발물 전문가(27417)는 별도 노드(기폭 15% 감소·덫 치명타 피해 40%). 교묘한 구조물 왼쪽 2개(33964·64295)는 기폭 시간 10%, 오른쪽 2개(27834·34449)와 프로스페로 쪽 22031은 덫 회복 10%. 교묘한 구조물 = 덫 스킬 레벨 +1·덫 한도 +1 | PoB dev 12/24 + 사용자 영상 IMG_0742(이미지 판독) | 데이터·관찰 | vaal.tools 링크는 출시 전 데이터라 이름·효과 표시가 다름 | 확인됨 |
| F383 | 정신력을 쓰지 않는 보조 젬은 개수 제한 없이 여러 스킬에 끼울 수 있음(예: 범위 확대 II, 원소 병기 II). 한 스킬에 같은 젬의 I과 II를 함께 쓸 수는 없음 | 사용자 12/25 | 관찰 | 이전 해석들 폐기 | 확인됨(사용자) |
| F384 | 정신력을 쓰는 보조 젬(식인·명상·정밀·약초학·활력·치명적인 전령 등)은 각 젬을 캐릭터당 1개씩만 쓸 수 있음. 서로 다른 젬끼리는 함께 가능. 정신력 비용(PoB dev): 활력 II 40, 정밀 II 20, 명상 II 20, 약초학 II 30, 식인 II 30, 냉정함 15, 치명적인 전령 20 | 사용자 12/25 + PoB dev 12/24 | 관찰·데이터 | | 확인됨 |
| F385 | 재사용 대기시간 사용 횟수는 하나씩 차례로 충전됨. 따라서 새로운 활력은 보유 횟수만 2배이고 지속 투척 속도는 0.6배(순간 폭딜용) | 사용자 12/25 | 관찰 | 이전 '동시 충전·0.5초마다 1개' 계산 폐기 | 확인됨(사용자) |
| F386 | Winter's Bite(겨울의 추위) 첫 타격에 보스가 무조건 동결됨. 사용자가 냉기 빌드에서 '회전 칼날' 스킬로 사용 | 사용자 12/25 | 관찰 | 1.0.1에서 확정 빙결은 적당 1회. 빙결 지속시간 보강은 Deep Freeze(빙결 지속 50% 증가, 타격 스킬) | 확인됨(사용자) |
| F387 | 뇌진탕 덫 스탯 설명(게임 데이터): 'Consumes Freeze on Hit to cause an icy blast / Consumes Ignite on Hit to fire Projectiles' — 점화된 대상을 맞히면 점화를 **소모**하고 투사체 발사, 빙결된 대상은 빙결을 소모하고 얼음 폭발. 투사체 폭발·점화 지대 반경 1.5m, 점화 지대 4초 | PoB dev 12/24 StatDescriptions/concussive_trap_statset_0·2 | 데이터 | 보스의 화염 덫 점화를 뇌진탕이 지움 → 보스 딜 약화 원인 후보. 사용자 인게임 확인(12/25): 뇌진탕이 터지면 점화가 없어짐 | 확인됨(데이터·사용자) |
| F388 | 몹이 몰려 있을 때 뇌진탕이 터지면 주변 전체가 넓게 불바다가 됨(투사체 폭발·점화 지대 연쇄). 점화 지대로 점화된 몹에게는 화염 덫 없이도 투사체가 나갈 때가 있음 | 사용자 12/25 | 관찰 | 맵핑 엔진 확인 | 확인됨(사용자) |
| F389 | 기폭자(Detonator) 축: 화염 덫·기폭(Detonate)은 기폭자 스킬. 흔적 없는 움직임(인필트레이터) = '지속형이 아닌 범위 화염 스킬은 기폭자 / 기폭자로 기폭된 스킬은 피해 20% 증폭'. 계산된 덫(Calculated Traps) = 적이 다가와도 발동 안 함, 기폭자로만 기폭, 덫 피해 15% 증폭. 기폭은 재사용 대기시간 없음(마나만), 깔아 둔 덫을 넓은 범위에서 놓은 순서대로 발동. 군주의 미궁 = 위해 요소 기폭 시 다트 덫 발동 | PoB dev 12/24 (tree 1.0.1, act_int.lua, sup_int.lua) | 데이터 | 화염 덫 일제 기폭으로 보스 겹침 확보 가능성. 연쇄 기폭·덫 한도·기폭 시간 인게임 확인 필요 | 확인됨(데이터) |
| F390 | 무기 세트 교체는 즉시 이뤄지고, 스킬을 쓰는 순간 그 스킬에 맞는 무기 세트로 자동 교체됨 | 사용자 12/25(이전에도 언급) | 관찰 | 석궁 폭발성 사격을 기폭자로 쓸 때 교체 부담 없음 | 확인됨(사용자) |
| F391 | 계산된 덫을 낀 화염 덫을 석궁 폭발성 사격으로 기폭하면 덫은 터지지만 점화가 걸리지 않음. 폭발성 사격 데이터에 never_ignite 스탯 있음 | 사용자 12/25 + PoB dev 12/24 act_str.lua | 관찰·데이터 | 원인 미확정(기폭자 속성 상속 여부). 기폭(Detonate)으로 기폭 시 점화되는지 52레벨 이후 비교 필요 | 확인됨(현상), 원인 추정 |
| F392 | 재의 중재자 기준값: 레벨 74, 생명력 배율 990%·기준 생명력 147,381, 피해 배율 450%, 저항 화염 45%/냉기 -15%/번개 0%/카오스 0%. 화염 씨앗 도넛 핵 18,307~27,461 화염(기준값) | S64 | 데이터 | 기준값은 고유 등급 보너스·지도 접사 제외. 실측 생명력은 일반 약 504만, 우버 약 2,260만으로 기재됨(S65) | 기재 확인(데이터 2차), 1.0 미확인 |
| F393 | 신성의 중재자 기준값: 레벨 79, 생명력 배율 990%·기준 생명력 246,035, 에너지 보호막 24,603, 피해 배율 320%, 저항 화염 -15%/냉기 0%/번개 45%/카오스 0%(다른 항목 -30%/30%). 최대 타격: 1페이즈 Extendo Volatile Explode 1,323~3,969 번개, 슬램 280%(물리), 2페이즈 Storm Blink Bolt 860~2,580 번개, 40% 페이즈 전환 | S64, S65 | 데이터 | 실측 생명력 자료 못 찾음. 재의 중재자 비율(약 34배)을 적용하면 약 840만(추정) | 기재 확인(데이터 2차), 1.0 미확인 |
| F394 | 1.0.0 패치노트 코퍼스(patch_1_0_0_delta.json)에서 Arbiter 검색 시 보스 변경 없음(Arbiter's Reach 보조 젬만 해당) | 저장소 코퍼스 | 원문 | 사용자 진술(1.0 보스 변경 공지 없음)과 일치 | 확인됨(코퍼스 검색 범위) |
| F395 | 신성의 중재자는 두 번 잡아야 함. 1차는 퀘스트 기원 핵, 2차는 비퀘스트 기원 핵으로 여는 강화판이며 더 강함. 2차 처치가 요새 전체 완료·아틀라스 포인트 지급(0.5.5 변경) | 사용자 12/25 + 가이드 다수(timesaver, fullboosts, mmom) | 관찰·전언 | 강화판의 생명력·피해 배율 수치는 찾지 못함. 판정 기준은 강화판으로 잡아야 함 | 확인됨(사용자), 강화 폭 확인 불가 |
| F396 | 존재감(Presence) 기본 반경 4m(base_presence_radius 40). 증가 출처: 트리 소형 10~25%·노터블 15~40%, 사파이어·루비 주얼 접두어 16~24%(범위 주얼 8~12%), 셉터 접미어 최대 66~80%, 타락 15~25%, 바알 신체 부위 Commanding Arm 고정 15~25%, 고유 Alpha's Howl(투구) "Presence Radius is doubled", Atziri's Contempt 60~80%, Viper's Pledge 30~60%, The Watcher in the Dark 46~55% | PoB dev cce19dd Data(ModItem/ModJewel/ModCorrupted/Bases/Misc, 트리) | 데이터 | 넓이 증가 → 반경은 제곱근 배율 | 데이터 확인 |
| F397 | 투구 룬 Legacy of The Vile Knight: 희귀·고유 적이 존재감 안에 있었던 누적 초당 명중 피해 4% 증가, 최대 200%. 결속(bonded) 효과: 존재감 범위 20% 증가 | PoB dev cce19dd ModRunes.lua | 데이터 | 보스전 피해 증폭 후보. 결속 효과 적용 조건 미확인 | 데이터 확인, 게임 미검증 |
| F398 | 공중에 떠 있는 몹은 얼지 않음 → 냉기 덫(얼음 폭발 동결 소모) 운용이 막힘. 은신으로 터뜨리라는 조언이 있으나 실전에서 쉽지 않음. 화염 빌드를 시도하는 이유 | 사용자 12/25 | 관찰 | 화염 덫이 공중 몹에게 발동·명중·점화되는지는 미확인(검증 필요) | 확인됨(사용자) |
| F399 | 공중이 아닌 몹도 가끔 얼지 않음(원인 불명, 사용자는 버그 의심). 냉기 덫은 동결이 안 되면 할 수 있는 게 없음 | 사용자 12/25 | 관찰 | Claude가 든 후보 4가지(동결 축적 부족, 면역 옵션, 소모 순서, 동결 직후 면역)는 사용자가 모두 아님을 확인(12/25). 버그 의심. 공식 포럼에 재동결 불안정·특정 보스 동결 버그 보고 있음(1.0 이전 포함) | 확인됨(현상), 원인 미확인 |
| F400 | 치명타 확률 계산 확인: 덫 무기 기본 10% × 무기 자체 40% 증가 = 14.00%(툴팁), 여기에 장갑 20%·목걸이 11%(전역 31% 증가) → 캐릭터 치명타 18.34% = 14 × 1.31 | 사용자 12/25(가시 덫, 툴팁) | 관찰 | 무기 자체 증가는 무기 수치에 먼저 곱해지고 전역 증가는 그 위에 곱해짐(엔진 예측 약 18%와 일치) | 확인됨 |
| F401 | 뇌진탕 덫 데이터: 충격파(물리, 범위 안 가스 구름 1초에 걸쳐 총 50% 확장) / 얼음 폭발(물리 100% 냉기 전환, 동결 소모) / 투사체(물리 100% 화염 전환, 점화 소모). 발동 스킬 유형에 Fire·Detonator 없음 | PoB dev cce19dd act_int.lua(ConcussiveTrapPlayer) | 데이터 | 충격파에 보이는 화염 피해는 무기의 추가 화염 피해에서 옴(사용자 툴팁 12/24) | 데이터 확인 |
| F402 | (정정) 가스를 없앤 것은 뇌진탕이 아니라 **두 번째 독 덫**: 두 번째 독 덫이 앞 가스를 화염 폭발시킴 | 사용자 12/25 | 관찰 | 원인 추정: 독 덫 발동 스킬 유형 = Area·Fire·Chaos·CreatesGasCloud(비지속) → 흔적 없는 움직임("비지속 범위 화염 스킬은 기폭 장치")으로 독 덫 자체가 기폭 장치가 됨. 기폭된 가스 폭발은 같은 전직의 20% 증폭도 받을 것으로 추정 | 확인됨(현상), 원인 추정 |
| F403 | 1.0.0 패치노트: "Fixed a bug where overlapping Gas Clouds exploding at the same time would sometimes hit the same target multiple times." / "Gas Clouds now always inflict a single Necrotic Poison ... A target cannot be affected by multiple poisons from Gas Clouds at once." | 저장소 코퍼스 patch_1_0_0_delta.json | 원문 | 겹친 가스 구름이 동시에 터지면 같은 대상에게 한 번만 맞음 → 독 덫을 겹쳐 깔아 한 번에 터뜨리는 누적은 불가(사용자 관찰 12/25와 일치). 시간차로 따로 터지는 경우는 각각 맞을 것으로 추정 | 확인됨(원문) |
| F404 | 기름 수류탄 + 독 덫 조합: 기름 깔고 → 가스 깔고 → 두 번째 독 덫이 가스를 터뜨리면 주변 전체가 불바다(기름이 불붙음). 그 위에 기름 수류탄을 다시 던지면 계속 불이 붙음 | 사용자 12/25 | 관찰 | PoB 키워드: 점화된 적·점화 지대·기폭 장치가 기름 바닥에 닿으면 불이 붙어 적을 점화(노출 유지). 불바다 점화의 크기가 어느 스킬 기준인지는 미확인 | 확인됨(현상) |
| F405 | 기름 수류탄 데이터(PoB dev cce19dd act_str.lua): 재사용 4초·저장 3회, 물리 100% 화염 전환, 기폭 시간 1.6초, 기름 바닥 6초, 기름 감속 40%. **기름 바닥 점화 = 주 무기 공격 화염 피해 합계의 150%를 "더 이상 증가하지 않는 피해"로 사용**(skill_main_hand_total_attack_fire_damage_permyriad_to_add_as_unscalable_damage_to_oil_ground_ignite 15000). 배율 20레벨 408% | PoB 데이터 | 데이터 | 기름 불바다의 점화 세기는 기름 수류탄 자체의 화염 타격(=석궁 피해 × 젬 배율 × 증가·증폭)에서 정해짐 → 석궁 피해와 기름 수류탄의 피해 보조 젬이 중요. 게임 미검증 | 데이터 확인 |
| F406 | 점화 지대: 위에 선 적에게 인화성을 반복해서 걸고 50%에 도달하면 점화. 기본 4초, 반경 2m. 노출: 기본 -30%, 4초, 희귀 30%·고유 50% 효과 감소. 점화 기본 크기 = 타격 화염 피해의 초당 20%, 기본 5초 | PoB KeywordPopups.lua | 데이터 | — | 데이터 확인 |
| F407 | 무기 퀄리티는 물리 피해 증가와 따로 곱해짐: 트라투스 대포 기본 53–123 + 추가 41–63 = 94–186, × (1 + 133% + 룬 36%) × 퀄리티 1.2 = 303–600(툴팁 일치). 퀄리티를 증가에 더하면 272–538로 불일치 | 사용자 12/25(격노 중심부 툴팁) | 관찰·계산 | 이전 답변의 "퀄리티는 증가에 더해짐" 가정 정정 | 확인됨 |
| F408 | 화염 덫으로 바닥에 불을 붙인 뒤 기름 유탄을 맞히면 몹 생명력이 쭉 줄어듦. 사용자 체감상 주 딜은 기름 유탄(기름 바닥 점화) | 사용자 12/26 | 관찰 | F405(기름 바닥 점화 = 기름 유탄 화염 피해의 150% 바탕)와 일치. 딜 비중 수치는 미확인 | 확인됨(현상) |
| F409 | 기름 유탄(보조 5칸, 저가 석궁): 물리 기절 축적 73% / 화염 기절 축적 15%, 주 무기 초당 점화 130.8~252.6, 인화성 강도 5~10% | 사용자 사진 12/26 (oil-grenade-fire-trap-5link-20261226) | 툴팁 | 타격 피해 대부분이 물리일 가능성 → '100% 물리→화염 전환' 전제와 충돌. 원소 병기 II 효율 낮을 수 있음 | 확인됨(표시)·해석 추정 |
| F410 | 효력 있는 노출 장착 상태에서 기름 노출 총 저항 속성 -30% 표시 (노출 효과 속성 30%는 파란 글씨) | 같은 사진 | 툴팁 | 기름 노출에 미적용 또는 툴팁 미반영. 빼고 비교 필요 | 검증 필요 |
| F411 | 점화된 기름 지대 추가 화염 피해 1940~5820(변경 불가), 기름 지대 반경 1.8m(범위 집중 장착), 화염 덫 폭발 반경 3.1m · 점화 지속 4.5초 · 점화 강도 증폭 180% | 같은 사진 | 툴팁 | — | 확인됨(표시) |
| F412 | 기름 유탄에서 원소 병기 II 제거 시 점화된 기름 지대 피해 1940~5820 → 1553~4656 (원소 병기 II = 기름 바닥 25% 증폭) | 사용자 실험 12/26 | 관찰 | 기름 바닥 피해는 보조 젬으로 키울 수 있음 | 확인됨(툴팁 변화) |
| F413 | 효력 있는 노출 제거 시 '노출 효과 속성 30%' 줄만 사라지고, 장착 시에도 기름 노출 총 저항은 -30% | 사용자 실험 12/26 + F410 | 관찰 | 툴팁상 기름 노출 강화 효과 없음. 실제 적용 여부는 체감 비교 필요 | 추정(툴팁 근거) |
| F414 | 덫 스킬(화염 덫)은 스킬 패널 DPS가 '—'로 표시됨 | 사용자 사진 12/26 | 툴팁 | 화염 덫 딜은 체감·툴팁 개별 수치로 판단 | 확인됨(표시) |
| F415 | 화염 덫 + 기름 유탄으로 보스 생명력이 30~40% 빠진 뒤 나머지가 순식간에 빠짐 | 사용자 12/26 | 관찰 | 원인 후보: 중증 기절(유탄 물리 기절 축적 73%), 치명타 점화로 더 강한 점화 교체, 노출·기름·점화 동시 성립. 미구분 | 확인됨(현상)·원인 검증 필요 |
| F416 | 영상 2개(접착 유탄 II: 토르비안 / 번제: 베네딕투스) 보스 생명력 바 0.25초 간격 측정: 생명력은 보스 상태 이상 줄에 주황 불꽃 아이콘(점화로 추정)이 있을 때만 감소(약 5~6%/초). 토르비안 21~37초 구간은 점화 아이콘 없이 63→60%로 정체 후 재점화 시 다시 감소. 베네딕투스 43~53초 정체는 보호막(파란 테두리) 구간 | 사용자 영상 12/26, Claude 프레임 판독(소리·자막 미확인) | 관찰 | F415 '30~40% 뒤 급감'은 가속보다 점화 끊김→재점화일 가능성. 보스가 달라 두 보조 젬 비교 불가. 아이콘 종류는 추정 | 확인됨(바 측정)·해석 추정 |
| F417 | 영상(02_07) 타바카이: 1단계 '몰락한 자' 96→20% 약 8초(약 9.5%/초), 변신 후 '삼켜진 자' 바 재충전, 97→약 3% 약 12초(약 8%/초). 점화 아이콘 끊김 없음. 65.5초 생명력 1,307/1,307 → 65.8초 0 (한 번에 사망), 보호막은 전투 내내 0~4/257. 사망 직전 플레이어 쪽 '-30%' 아이콘 | 사용자 영상 12/26, Claude 프레임 판독(소리 미확인) | 관찰 | 점화가 유지되면 딜은 충분. 사망은 사용자 확인 결과 패턴 대응 실수(보스 앞에 있어야 했음)로, 방어 부족의 근거로 쓰지 않음. 기름 유탄 보조 젬은 접착 유탄 II(사용자 확인) | 확인됨(바·생명력 표시)·해석 추정 |
| F418 | 화염 덫 재사용 대기시간 현재 2.9초, 충전 4~5개(사용자 기억). 보스전에서 덫을 1~2초마다 던지며, 기름 유탄을 섞어 쓰는 동안 충전이 차서 덫이 떨어지지 않음 | 사용자 12/26 | 전언 | 치명타 복권 횟수가 많아 판별 딜 편차 작음 → 스킬 레벨 1 ≈ 캐릭터 치명타 약 3.3~4%p, 무기 국소 치명타 최대 ≈ 덫 레벨 1. 진실의 순간 조건은 자주 꺼질 가능성 → 트리 v7 권장 | 제공됨(내용 미검증)·충전 수 확인 필요 |
| F419 | 1.0: 주얼에 치명타 확률 옵션이 더 이상 붙지 않음("Critical Hit Chance Modifiers can no longer roll on Jewels"). 주얼에는 치명타 피해 보너스와 '치명타로 거는 피해 상태 이상 강도 12~18% 증가'(접두사)가 모든 주얼 종류에 붙음. 치명타 확률 접미사는 장갑·투구 10~34%(58레벨 30~34%), 목걸이 최대 35~40%(72레벨) | 1.0 패치노트 원문(코퍼스) + PoB dev cce19dd ModItem·ModJewel | 원문·데이터 | 12-26 Claude가 '주얼로 치명타 확률 확보'를 권한 것은 오류 → 철회. 치명타 확률은 장갑·투구·목걸이, 주얼은 치명타 점화 강도·치명타 피해 | 확인됨 |
| F420 | 뇌진탕 덫 설명: 점화된 대상은 투사체를 내보내고, 투사체가 닿으면 폭발하며 그 점화를 불붙은 바닥으로 퍼뜨림("Ignited targets release Projectiles that explode and Spread the Ignite as Ignited Ground on impact"). 사용자 관찰(12/26): 투사체가 몹에 맞아 폭발 → 몹이 죽거나 불붙고 그 바닥에도 불이 붙음 → 뇌진탕만 계속 던지며 진행 가능 | PoB dev cce19dd Data/Skills 설명 + 사용자 | 데이터·관찰 | 사용자 보충(12/26): 지금은 투사체 한 방에 대부분 죽음. 바닥 불은 피해보다 연쇄 유지 역할 — 밟은 몹이 점화되고, 투사체에 맞고 살아남은 몹도 점화 상태라 다시 뇌진탕을 던질 수 있음. 맵핑은 투사체 피해(처치) + 점화 연쇄(바닥 확산)로 굴러감. 퍼진 바닥 점화가 원래 점화 강도를 이어받는지는 검증 필요 | 확인됨(문구)·강도 승계 추정 |
| F421 | 원소 약화: 스킬 태그에 화염·냉기·번개·주문·저주가 모두 있음. 모든 원소 저항 감소가 젬 레벨당 1%p씩 커짐(1레벨 −40, 20레벨 −59, 25레벨 −64, 30레벨 −69). 낮은 레벨에는 저주 대상 레벨 상한이 있음(15레벨 74, 16레벨 76, 17레벨 78, 18레벨부터 상한 없음) | PoB dev cce19dd Data/Skills/act_int.lua ElementalWeaknessPlayer | 데이터 | 화염 스킬 레벨 옵션(화염꽃 +5 등)이 원소 약화에도 붙는다는 뜻. 상한은 '유효 레벨' 기준인지, 인게임에서 막히는지 검증 필요 | 확인됨(데이터) |
| F422 | 화염꽃 목걸이: 모든 화염 스킬 레벨 +5. 타락 안 된 것을 사야 함(할당 옵션 사용) | S66 가이드 기재 | 전언 | 가이드는 이것으로 원소 약화 레벨을 올림. 우리 빌드에선 화염 덫·원소 약화 둘 다 오름 | 제공됨(내용 미검증) |
| F423 | 바람의 괴성 장화: 멸망의 속삭임 키스톤(저주 1개 추가, 저주 활성화 지연 2배)이 붙고, 장화가 저주 활성화 지연을 없앰 | S66 가이드 기재 | 전언 | 저주 2개를 동시에 거는 수단. 저주 버튼이 하나 늘어남 | 제공됨(내용 미검증) |
| F424 | 덫 무기 소켓에 영혼핵을 끼울 수 있음. 대신 지금 끼운 것(물리 피해 18% 증가)을 빼야 함. PoB: 냉기 캐릭터 무기(물리 피해 증가 합 189%) 기준 무기 지역 물리 18% = 화염 덫 점화 +5.9%·타격 +5.7%, 점화 강도 40%(Puhuarte) = 점화 +26.7%. 화염 덫·뇌진탕 덫 모두 무기 피해 기반(baseMultiplier) | 사용자(12/26) + PoB dev cce19dd (pinnacle-amp-20261226/wep18.lua) | 관찰·데이터 | 사용자 무기(가시 덫)의 물리 증가 합이 작을수록 18%의 가치가 커짐. 뇌진탕 덫 맵핑 피해도 같이 줄어듦 | 확인됨(사용자)·수치 추정 |
| F425 | 웨이스톤 몬스터 원소 저항 옵션(접미): +20~24 / +25~29 / +30~34 / +35~40%. 화염 단독 옵션 없음 | S67 vhpg(스냅숏 12/20) | 위키 | 점화는 관통 영향 없음 → 저항 감소(원소 약화)로만 상쇄. 맵핑은 원소 약화 미사용이라 그대로 손해 | 제공됨(내용 미검증) |
| F426 | 웨이스톤 상태이상 한계치 옵션(접미, 기절 한계치와 묶임): 30~39 / 50~59 / 70~79%. 점화 확률은 적중 화염 피해가 대상 상태이상 한계치의 4%(또는 가연성 5%)당 1%. 가연성은 누적되고 인스턴스마다 8초 | S67 vhpg + poe2wiki Ignite·Ailment | 위키 | 한계치 79% 증가 → 같은 적중의 점화 확률 약 1/1.79(−44%) (계산 추정). 점화 피해 크기는 적중 피해 기준이라 한계치와 무관(추정) | 제공됨(내용 미검증) |
| F427 | 웨이스톤 몬스터 저주 효과 감소 옵션(접미): 20~30 / 30~40 / 40~50% less | S67 vhpg | 위키 | 맵 보스에 원소 약화 효율을 깎음 | 제공됨(내용 미검증) |
| F428 | 웨이스톤 재사용 대기시간 회복 속도 감소(15~20 / 20~25 / 25~30% less), 생명력·에쉴 회복 속도 감소(20~29 / 30~35 / 36~40% less), 최대 플레이어 저항 −3~−10%, 몬스터 원소 관통 6~16%, 몬스터 생명력 10~30% more | S67 vhpg | 위키 | 덫은 재사용 대기시간이 있어 쿨 감소 옵션이 맵핑·보스 둘 다 깎음(추정). 회복 감소는 '회복속도 포기 불가' 기준과 충돌 | 제공됨(내용 미검증) |
| F429 | 서판 칸: 웨이스톤 모드 0~2개 1칸, 3~5개 2칸, 6개 이상 3칸 | S68 | 위키 | 기준을 'T15 4모드 + 서판 2개'로 둠. 6모드면 3칸 | 제공됨(내용 미검증) |
| F430 | 희귀 서판: 접두 2 + 접미 2(최대 4모드). 리갈로 승급하려면 아틀라스 Environment of the Exceptional + Divine Power(피나클 보스 처치 필요) | S68 | 위키·전언 | 희귀 서판은 피나클 이후 | 제공됨(내용 미검증) |
| F431 | 서판 접미 of Undertaking '맵 랜덤 모드 +1'(1.0에서 1~2 → 1), of Contest '고유 몬스터 희귀 모드 +1', 접두 Challenger's '몬스터 효율 10~15%'. 방사능 서판 지역 레벨 +1(겹침 미확인) | S68 | 위키 | 랜덤 모드는 피할 모드가 붙을 수 있음 → 계산기에 최악의 경우 표시 | 제공됨(내용 미검증) |
| F432 | 사용자 관찰(12/26, 냉기 캐릭터): 공중에 떠다니는 몬스터가 동결되지 않아 쫓아다니다 사망. 관련 전언: 공식 포럼 얼리 액세스 버그 보고 'Enemies can become immune to freeze' — 동결 누적을 Primed 이상 쌓은 뒤 동결 표식을 걸고 동결 소모 스킬로 치면, 표식이 바로 터진 것처럼 누적이 사라지고 이후 동결 누적이 영구히 안 쌓임(냉각은 됨) | 사용자 + pathofexile.com/forum/view-thread/3947555 | 관찰·전언 | 우리 냉기 빌드는 동결 표식 사용. 공중 몹 문제가 이 버그인지, 공중 몹 고유 판정인지 미확인. 테스트: 동결 표식을 빼고 같은 몹이 어는지 | 확인됨(사용자 관찰)·원인 미확인 |
| F433 | 사용자 관찰(12/26, 냉기 캐릭터): 가부장 보스가 전투 중 갑자기 덫을 아무리 던져도 동결되지 않아 포기. 후보 원인: (1) poe2wiki — 보스는 동결될 때마다 동결 한계치가 오르고 시간이 지나면 기본값으로 돌아옴, (2) 보스 동결 면역 구간(예: 0.5.4b에서 Tor Gul의 동결 면역 구간 대부분 제거), (3) F432의 동결 표식 버그(영구 면역) | 사용자 + poe2wiki Freeze + poe2db 패치 이력 + 포럼 3947555 | 관찰·위키·전언 | 가르는 법: 동결이 안 될 때 잠시 기다리면 다시 어는지(1), 특정 체력 구간만 그런지(2), 동결 표식 없이도 그런지(3). 보스 공략이 동결에 기대면 위험 → 화염 캐릭터는 이 문제와 무관 | 확인됨(사용자 관찰)·원인 미확인 |
| F434 | 사용자 관찰(12/26, 냉기 캐릭터): 심연 콘텐츠의 특정 몬스터 한 종류는 절대 동결되지 않음. 검색으로 해당 몬스터의 동결 면역 근거는 못 찾음. 참고: 심연 몬스터는 주변에서 죽은 몬스터의 희귀도·모드를 흡수하고 일부는 심연 모드로 바뀜(poe2wiki Abyss), 주기적 무적 같은 모드도 있음(포럼 전언) | 사용자 + poe2wiki Abyss·Abyss monster + 포럼 3850906 | 관찰·위키·전언 | 몬스터 이름 확인 후 위키에서 면역 여부 확인 필요. 냉기 빌드는 심연 서판·심연 콘텐츠를 위험 요소로 볼 것 | 확인됨(사용자 관찰)·원인 미확인 |
| F435 | 점화 면역 위험 점검: 몬스터 모드 '화염·점화 저항(Fire and Ignite Resistant)'의 점화 저항은 '점화 지속시간 감소'이며 내 점화 지속시간 증가/감소와 합연산 — 합이 −100% 이하가 되면 사실상 점화 면역(포럼 3423756·3559584, 얼리 액세스 시기). 우리 화염 덫 구성의 Swift Affliction II는 '−10% final'(곱연산, PoB 데이터)이라 합에 안 들어감. Lasting Trauma(+20% 지속)는 이 모드를 상쇄하는 쪽 | 포럼 + PoB dev cce19dd sup_dex.lua | 전언·데이터 | 사용자: 냉기는 지도 보스·심연 몹·가부장·공중 몹이 안 얼어서 점화 빌드 시작. 점화는 확률(가연성 누적)·지속시간만 줄고 영구 차단은 지속시간 감소 합연산 −100%에서만 | 전언·추정 |
| F436 | 신성한 중재자: 레벨 퀘스트판 79 / 반복판 82. 생명력 = 해당 레벨 일반 몹의 990%, 피해 320%, 방어도 40%, 에쉴 = 생명력의 10%. 2페이즈 진입 시 생명력 전부 회복(날개 없는 형태). 피해: 물리·번개 | S69 | 위키 | 페이즈당 생명력을 '일반 몹 × 9.9 × 고유 숨은 배율 29(F 기존 MonsterUnique2)'로 추정하면 레벨 82에서 약 946만, 2페이즈 합 약 1,892만. 9.9만 적용이면 33만으로 공략들의 권장 DPS와 맞지 않음 → 29배 곱한 쪽 채택(추정) | 제공됨(내용 미검증) |
| F437 | 신성한 중재자 저항(1.0): 0.5.5에서 전 원소 저항 제거, 번개 저항 + 화염 취약. 자료별 수치: 화염 −30% / 냉기 0 / 번개 30%(cfnboost), 화염 0% 최저(metabot), 번개 75%(poe2wiki, 158일 전 = 0.5.5 이전일 가능성) | S69 | 위키·전언 | 기존 PoB 피나클 계산(적 화염 저항 30%)은 이 보스에 대해 과소평가. 화염 −30%면 점화 피해 약 ×1.58(원소 약화 18레벨, 저주 효과 −50% 가정) | 제공됨(내용 미검증)·자료 충돌 |
| F438 | 평가(채택 안 함): 공략 사이트 권장 — 생명력 6,000+ 또는 에쉴 ~12,000, 번개 저항 87%+, DPS 1M+ (switchbladegaming); T15 맵에 익숙하고 4차 전직 권장(dualshockers) | S69 | 평가 | 기록만, 판정에 쓰지 않음 | 평가 |
| F439 | PoB-PoE2(dev cce19dd) 화염 덫: 묶음 계산에 재사용 대기시간이 적용되지 않음(Cooldown 없음, 속도 1.79/초) → 점화 적용 횟수(IgniteStackPotential) 8.99로 가정. 점화는 가장 강한 하나만 적용되므로 이 가정이 치명타 점화 비중과 점화 DPS 절대값을 키움. 적용 3회로 고정하면 점화 DPS −37%. 젬 데이터: 재사용 대기시간 6초, 저장 2회 | PoB 데이터·코드(CalcOffence 5765~5878) | 데이터 | 이전 피나클 처치 시간 전부 낙관적. 실제 적용 횟수 측정 필요(CQ) | 확인됨(PoB 코드) |
| F440 | 에센스(1.0): 상급 에센스는 마법 아이템에 옵션을 하나 추가하며 희귀로 바꿈, 완벽한 에센스는 희귀 아이템 옵션 하나를 무작위로 바꿈(사용자 확인). PoB 데이터: Essence of Seeking 덫 무기 국소 치명타 27~36%, Greater 37~46%, Perfect Essence of Seeking은 갑옷 전용(받는 치명타 피해 감소). 덫 무기 덫 스킬 레벨 접미 +3(아이템 레벨 36)·+4(55)·+5(81), 물리 % 155~169(75)·170~179(82) | 사용자 + PoB dev cce19dd Essence.lua·ModItem.lua | 관찰·데이터 | 무기 제작: 마법 물리%+덫 레벨 → 상급 Seeking으로 치명타 추가하며 희귀 → 엑잘티드 | 확인됨(사용자·데이터) |
| F441 | 성유작은 덮어쓸 수 없음 — 이미 성유작된 목걸이에는 다른 노터블을 넣을 수 없음(사용자 확인). 정신력 접두는 갑옷(최대 57~61, 아이템 레벨 78)과 목걸이(최대 47~50, 54)에만 붙음(PoB ModItem) | 사용자 + PoB | 관찰·데이터 | Lasting Trauma를 쓰려면 성유작 안 된 목걸이가 필요. 거래소 검색에서 성유작 여부 확인 | 확인됨(사용자·데이터) |
| F442 | 영상 전언(S70): 피의 요람 플라스크는 스킬에 생명력을 소모하면 충전이 회복 → 생명력 소모(혈마법) 빌드에서 암브로시아 I(번개 피해 약 70% 획득, 플라스크 충전 14% 소모)을 사실상 상시 유지. 함성은 전투 대상이 아닌 적에게도 명중 → 보스전 전에 타락한 피를 미리 걸 수 있음. 지진 함성 + 원소 노출 + 노출 효과 증가로 보스 저항을 음수로. 어쌔신 전용 코인으로 지능 요구 스킬 레벨 +2(원소 약화 26레벨) | S70 | 전언 | 우리 화염 덫 빌드: 마나 소모·덫 폭발은 발동 스킬이라 암브로시아 적용 가능성 낮고(PoB 젬 데이터: 발동·대리 스킬 제외), 번개 피해는 점화에 안 들어감 → 해당 없음. 노출 중첩 아이디어만 참고(원소 노출 보조) | 제공됨(내용 미검증) |
| F443 | PoB dev: Detonate Dead 시체 생명력 미설정 시 enemyLevel의 일반 몬스터 생명력(82레벨 32,956)을 쓴다(CalcOffence.lua 2638) | PoB 코드 | 원문(코드) | 확인됨 |
| F444 | 이전 판 시체 폭발 보스전은 자기 하수인 시체를 Sacrifice로 터뜨리는 방식(S73). 1.0 적용 여부 | S73 | 전언 | 검증 필요 |
| F445 | PoB dev: Sacrifice(Tier 14, 정신력 60) — 되살아나는 언데드 하수인을 시체 대신 사용, 부활 −40% more(20레벨), 품질당 부활 +0.25%, 대체 품질 하수인 생명력 | PoB 데이터 | 원문(데이터) | 확인됨 |
| F446 | PoB dev: Detonate Dead 20레벨 시체 생명력의 10.7%를 물리 피해(+고정 피해) | PoB 데이터 | 원문(데이터) | 확인됨 |
| F447 | PoB dev: Enezun's Charge(현행판) 주문 피해 36~45% more, 80~100% 증가, 시체 미파괴 25%, Volatile Dead 부여 | PoB 데이터 | 원문(데이터) | 확인됨(게임 내 미확인) |
| F448 | PoB dev: Corpse Conservation 25%, Meat Recycling 15% 시체 미파괴 | PoB 데이터 | 원문(데이터) | 확인됨. 합산 여부 검증 필요 |
| F449 | PoB dev: 해골 하수인 젬에 수량 스탯 없음 → 젬당 1기로 계산 | PoB 데이터 | 추정 | 검증 필요 |
| F450 | 희생 하수인의 시체 생명력 = 하수인 최대 생명력 (PoB는 설정값으로만 받음) | 모델 가정 | 추정 | 검증 필요(핵심) |
| F451 | PoB dev: 젬링 Advanced Thaumaturgy "젬 품질이 추가 효과를 부여" — 희생·해골 대체 품질(하수인 생명력)이 함께 적용 | PoB 데이터 | 원문(데이터) | 확인됨(게임 내 미확인) |
| F452 | 셉터와 덫은 동시에 사용할 수 없다 (사용자 지적 2026-12-30) | 사용자 | 제공됨 | 사용자 게임 지식, 내용 미검증 |
| F453 | PoB dev: Cluster Trap 재사용 대기 8초·저장 1회, 투사체 15개, 기폭 3초, 꿰뚫기 크기 +200% final | S75 대조 | 원문(데이터) | 확인됨 |
| F454 | PoB dev: Rearm II 덫 재무장(초과) 확률 35% | S75 대조 | 원문(데이터) | 확인됨 |
| F455 | PoB dev: Feeding Frenzy II 하수인 피해 35% more, 받는 피해 30% more (I: 30%/20%) | S75 대조 | 원문(데이터) | 확인됨 |
| F456 | PoB dev: Coward's Legacy 현행판 — 힘 −20~−10, 민첩 +20~30, 이동 5%, 플라스크 회복 30~40%, 절망 저주, 항상 낮은 생명력. 재생 옵션 없음. "Cultivated 변형판 재생 2~3%/s" 주장은 PoB 데이터에 없음 | S75 대조 | 원문(데이터) / 전언 | 기본판 확인됨, 변형판 확인 불가 |
| F457 | PoB dev: Shroud는 단검 필요. "연막 사용 시 단검 세트로 자동 교체, 덫 사용 시 복귀"는 모발리틱스 인용 | S75 | 원문(데이터) / 전언 | 단검 필요 확인됨, 자동 교체 검증 필요 |
| F458 | PoB dev: Raise Husk는 매초 생명력이 줄어드는 단명 하수인. 해골 리버 데이터에 꿰뚫기 스탯 없음(S75의 +20% 주장 미확인) | S75 대조 | 원문(데이터) | 확인됨 |
| F459 | PoB dev: Fan the Flames II 폭발은 never_ignite(자체 점화 없음)이고, 처음 맞은 대상의 점화를 폭발에 맞은 다른 대상에게 퍼뜨린다. 재사용 0.1초·저장 5. I 단계는 확산 없음. 뇌진탕 덫도 never_ignite | PoB 데이터 | 원문(데이터) | 확인됨 |
| F460 | 사용자 실측(2026-12-31): 점화된 적에게 뇌진탕 덫 → 투사체 폭발이 점화를 남기고, 부채꼴 화염은 새 점화를 걸지 않음. 뭉친 몹은 거의 동시에 연쇄 폭발하며 전멸, 몹이 많을수록 위력 증가 | 사용자 | 관찰 | 게임 내 관찰 |

## 빌드별 미확인 전제 (질문 목록)
새 자료를 볼 때 아래 질문에 답하는 내용이 있는지 먼저 찾는다. 답을 찾으면 항목 ID를 적는다.

### Claude · 쉐도우 현행판(인필트레이터 재무장 덫 공방) https://github.com/gonyhon/POE2-Collaboration/issues/3#issuecomment-7538690092
| Q | 질문 | 답한 항목 |
|---|---|---|
| CQ1 | Izaro's Prototype 토템이 덫을 실제로 반복 발동시키는가, 다시 준비된 덫이 남는가 | F083(공식 시연: 반복 기폭 — 부분 해결). 반복 상한·덫 지속·재기폭 피해 크기는 미해결 |
| CQ2 | 인필트레이터 '목표' 노드의 배타 관계와 포인트 수 | F049 일부(Grand Heist 3택1. 목표 노드 배타는 여전히 미확인) |
| CQ3 | 덫 무기 기본 피해와 20레벨 덫 수치 | — |
| CQ4 | 궤뚫기 중첩 20 한도가 실전에서 얼마나 빨리 차는가(부여 대 추출 비율) | F002 일부 |
| CQ5 | 레벨링 구간 단검↔덫 무기 세트 전환 비용 | — |
| CQ6 | Embrace the Night 실제 방어 체감과 스피릿 없는 운용 손실 | — |
| CQ16 | Grand Heist에서 Izaro's Prototype(재무장 엔진)과 Maligaro's Perfection(궤뚫기 추출 +1) 중 어느 쪽이 피나클·T15에서 나은가 | F049 |
| CQ17 | Izaro 토템 파동이 뇌진탕 덫도 다시 터뜨려 빙결된 보스에 Icy Blast를 반복하는가, 빙결 소모 한도(유니크 3회) 뒤 재빙결 주기는 얼마인가 | F051, F052 |
| CQ26 | Izaro 토템의 재무장이 덫 스킬의 사용 횟수·재사용 대기·마나 비용을 소모하는가(F104). 소모한다면 반복 횟수는 덫 재사용(6초, 2~3회 + Expert Planning)에 묶여 토템 엔진의 이점이 크게 줄어든다 | F104, F083 |
| CQ27 | The Pandemonius의 저항 반전과 노출(Cold Exposure)·저주의 저항 감소를 함께 쓰면 이득인가(적용 순서 미기재) | F113, F108 |
| CQ28 | Gloomform의 존재감 실명이 인필트레이터 Stolen Sight 조건("a Blinded enemy is in your Presence")을 채우는가 | F114 |
| CQ29 | "은신 해제로 발동한 덫" 노터블 3종이 연막(은신) → 덫 운용에서 실제로 발동하는가. 은신 중 깐 덫이 은신 해제 때 터지는 방식인지 | F123 |
| CQ30 | Specialty Sapper의 빙결 소모 +1회가 유니크 빙결 소모 한도(3회)에 더해지는가, Icy Blast 소모에도 적용되는가 | F123, F052 |
| CQ31 | 고정(Immobilisation) 축적 증가가 빙결 축적에 적용되는가(쉐도우 시작 노드 치환으로 빙결 축적 소형이 고정 축적으로 바뀜) | F127, F150(정의상 빙결 포함 — 적용 쪽으로 기움) |
| CQ32 | Calculated Traps의 "기폭 스킬로만 발동"에서 이자로 토템 파동이 기폭으로 인정되는가 | F128, F131 |
| CQ33 | Escalating Totems의 스킬 속도 증가가 이자로 토템 파동 주기에 적용되는가(파동 주기는 재사용 회복 속도를 받는다고 기재) | F128, F124 |
| CQ34 | 은신 중 Detonate가 은신을 깨고, 그 덫이 "은신 해제로 발동"으로 인정되는가(Prospero's Pact·Devastating Devices·Careful Planning 47994 적용 여부, CQ29 구체화) | F132, F133, F123 |
| CQ35 | Detonate가 준비 전(0.4초) 덫과 이자로 토템이 붙잡은 덫도 발동시키는가 | F132, F124 |
| CQ36 | 납 덫·무거운 덫의 100% 재무장이 덫 지속시간 끝까지 발동마다 반복되는가, 재무장 시간 4초에 재사용 회복이 적용되는가 | trap-mechanics-1.0.md 1·5절 |
| CQ37 | 연막 재사용 대기 출시판 값(9.00초 vs 7.40초) | F136, F054 |
| CQ38 | Beguiling Shades의 1초 회피가 고유 몬스터 탐지에도 통하는가, 연막 망령 1개로 몇 번인가 | F135, F134 |
| CQ39 | 은신 중 이자로 파동이 덫을 발동시키는가, 은신 중 재사용 회복이 멈추는가(위키 단독 기재) | F124, trap-mechanics-1.0.md 4절 |
| CQ45 | 보스(유니크)가 빙결되기까지 걸리는 시간: 동결의 덫 2개 / + Freeze 보조 / + 빙결 표식 | F146, F148 · F167(1막 보스 대부분 빙결 2회 — 전언) |
| CQ46 | 유니크 보스 빙결 1회에 뇌진탕 덫 Icy Blast가 실제로 몇 번 나가는가(기본 3회, Specialty Sapper +1) | F147 |
| CQ47 | Winter's Bite의 Opening Blow 빙결이 유니크 보스도 즉시 얼리는가, 연막·Ethereal Knives 명중에도 적용되는가 | F156, F157 · F166(보스 빙결 기준치 상승) · F165(드롭 불가 표시) · F360(S60: 보스 95% 이상 구간 칼날 선해 명중으로 계속 빙결 관찰) |
| CQ48 | 덫 세트로 던진 덫이 세트 2 활성 중 터질 때 피해와 단검 옵션이 어떻게 적용되는가(투척 시점 고정 대 발동 시점 세트) | F153 |
| CQ49 | Taryn's Shiver '언 적 받는 피해 증가'가 세트 교체 뒤에도 남는 디버프인가 | F162, F152 |
| CQ50 | Fidelio Curtain Call이 Freezing Mark 발동마다 은신을 주고 Detonate 매복이 성립하는가, Conceal이 붙는가 | F160 |
| CQ51 | 연막을 단검 1자루(보조 손 비움)로 쓸 수 있는가 | F155 |
| CQ52 | Winter's Bite가 1.0에서 실제로 구해지는가(거래소 매물·드롭 보고) | F165 · F361(S60: 시세 상승 전언 → 거래 가능 추정) |
| CQ53 | 연막이 덫 충전을 돌려주는가, 준다면 출처는 무엇인가 | F172 |
| CQ54 | 동결의 덫 작은 폭발이 각각 꿰뚫기를 추출하는가, 추출 1회당 Ice Fragments 수 | F177 |
| CQ55 | 얼음 쐐기 버프가 적이 밟거나 기폭으로 터진 덫의 빙결에도 발동하는가 | F179 |
| CQ56 | 이자로 토템에 정지된 덫을 기폭이 터뜨릴 수 있는가 | F029, F083 |
| CQ57 | Long Fuse가 Ice Fragments에 적용되는가 | F178 |
| CQ58 | 원소 약화의 유니크 보스 적용률 | F181 |
| CQ59 | 룬 bonded 효과 적용 조건 | F182 |
| CQ60 | 1.0 무기 세트 전용 패시브 점수 | F092 |
| CQ61 | Vestige of Darkness 1.0 획득 가능 여부 | F183 |
| CQ62 | 신경독소·행동 불가 상태의 대상에 동결 축적이 쌓이는가 | F197(관찰만) |
| CQ63 | 연막 사용 시 덫 사용 횟수 1회 충전이 노드·젬 효과인가 기본 효과인가 | F198(관찰만) |
| CQ64 | 보스 동결 한계치 +500%/14초 중첩이 1.0 실측과 같은가 | F199(PoB 모델) |
| CQ65 | 독 덫 구름이 화염 덫(기폭기) 명중으로 터지고, 재무장된 화염 덫도 다시 터뜨리는가 | F204(데이터 태그만) |
| CQ66 | Weaver's Trap에 넣은 덫이 자기 보조 젬을 유지하는가 | F205·F206(추정: Weaver 보조만) |
| CQ67 | 보스 점화 확률이 고유 배율 없는 상태이상 한계치로 계산되는가 | F200(PoB 모델) |
| CQ68 | Tul's Stillness로 얻은 카오스가 냉기·원소 증가를 받는가 | — |
| CQ69 | Uhtred's Constellation이 Weaver 투척 덫을 서로 다른 재사용 대기 스킬로 세는가 | — |
| CQ70 | 이자로 파동이 독 덫·화염 덫도 반복 발동하는가, 덫 사용 횟수를 쓰는가 | — |
| CQ71 | 보조 젬 중복 규칙(F208)이 1.0에서도 같은가 | F208(위키) |
| CQ72 | 엮는 자의 덫 안의 스킬이 9개 장착 한도에 들어가는가 | — |
| CQ73 | 번제가 뇌진탕 Icy Blast에 화염 추가를 주는가, 엠버 점화 확산을 막는가 | F213 |
| CQ74 | 살상 본능: 혼합안에서 생명력 가득 상태가 얼마나 유지되는가(ES가 먼저 깎이는가) | — |
| CQ75 | 빙결 3종을 빼도 맵 빙결 제어가 충분한가(Honed Blade 공격안의 전제) | F192 |
| CQ76 | 동결의 덫 작은 폭발이 어떤 배치로 퍼지는가, Icy Blast로 옆 적이 실제로 어는가(맵핑 빙결 연쇄) | F218 |
| CQ77 | 화살침 덫에 어떤 보조를 달아야 빙결·피해에 기여하는가(물리 투사체, 무기 원소 추가 피해 반영 여부) | F223 |
| CQ78 | 엮는 자의 덫 두 번째 투척(8초 안, 같은 자리)의 화염 덫이 앞 투척의 독 구름을 터뜨리는가 / Lead Trap 재무장(4초 뒤)으로 다시 터진 화염 덫이 같은 투척의 구름을 터뜨리는가 | F231 |
| CQ79 | 엮는 자의 덫 없이 Echoing Flames(최근 점화 시 원소 피해 30%)가 켜지는가 — Climate Change의 언 대상 화염 추가 피해로 보스에게 점화가 걸리는가 | F238 |

### Claude · 듀얼리스트 현행판(개정 3: 마스터 앳 암즈 「핏빛 서약」 쌍검 출혈, 기사는 갈래 A) https://github.com/gonyhon/POE2-Collaboration/issues/3#issuecomment-7543381748
| Q | 질문 | 답한 항목 |
|---|---|---|
| CQ7 | (폐기 판본 질문) 회오리 이전 캠페인 정리력 | F013, F017·F037(회오리 7티어) — 현행판에선 1~21레벨 정리력으로 유지 |
| CQ8 | (폐기 판본 질문) Echoing Strikes가 Haemorrhage를 따라 쓰는가 | 현행판에서 불필요 |
| CQ10 | 기사 영광 생성 노드가 강철 비의 영광을 시간만으로 채우고, 그 소모가 Honourbound 용맹으로 이어지는가 | F047 일부 |
| CQ11 | 맵 전투에서 강력 기절 빈도(모래 태세 가동률) | — |
| CQ12 | 메아리치는 타격(주문) 사용이 준비·모래 태세를 끊는가 | F018(S5 "끊지 않는다" 진술) |
| CQ13 | 기사 전직 포인트 배치·노드 연결 | F047 |
| CQ14 | 무기 세트를 바꿔도 준비·핏빛·모래 태세가 유지되는가(갈래 B 성립 조건) | S8 관찰 진술, F068(공식 시연 간접 시사). **F049로 쌍검 단일 세트 핏빛 회오리가 가능해져 질문의 중요도 하락** |
| CQ15 | 무기 세트 교체 지연과 세트별 패시브 포인트 배분 비용 | — |
| CQ23 | 출시판에서 쌍검이 패링을 주는가(개정 2 기본 축의 핵심 전제) | F066(공식 시연, 8월 판본) vs F046(0.5.5 툴팁) — 충돌 |
| CQ24 | Righteous Bastion(막은 피해 → 보호막)이 패링 막기에도 적용되는가 | — |
| CQ18 | 실혈 파열이 다른 출처(회오리 피의 파장, Squire)의 출혈에도 작동하는가 | — |
| CQ19 | Blood of the Arena의 혈액 상실이 피 묻은 칼날의 '출혈을 걸었으면 핏빛 태세' 조건을 만족시키는가 | F075(툴팁상 출혈 아님 → 불확실) |
| CQ20 | Defensive Styles ③의 자동 흘려 막기가 보스 명중에도 일정하게 격분 충전을 주는가(주기·조건) | F076 |
| CQ21 | Conviction의 '최후 타격 2회 연속'이 천공 드릴·실혈 최후 타격에 모두 적용되는가 | F078 |
| CQ22 | 같은 무기 숙련을 여러 세트에 고를 수 있는가, 마스터 앳 암즈 노드 경로·포인트 수 | F077, F082(숙련은 무료 노드 — 부분 해결. 중복 선택·포인트 수는 미해결) |
| CQ25 | 혈액 상실만 쓰는 갈래 C(세트 3 창 Blood Hunt)가 출혈 축보다 강한가. Blood Hunt가 출혈을 소모해 실혈 파열과 충돌하는 손실은 얼마인가 | F087, F088, F089 |

### Claude · 석궁 위치헌터 https://github.com/gonyhon/POE2-Collaboration/issues/3#issuecomment-7537496955
| Q | 질문 | 답한 항목 |
|---|---|---|
| CQ9 | 보스 단일 상황에서 Galvanic Rounds 연쇄 대상이 없을 때 Stormblast Bolts 기폭 수단 | F096(볼트가 연쇄 대상일 가능성 — 부분) |

### Claude · 석궁 후보(2026-12-16) build-references/crossbow-1.0/fullscope-comparison-2026-12-16.md (boss-first-candidates는 폐기)
| Q | 질문 | 답한 항목 |
|---|---|---|
| CQ80 | 파편 탄환 볼트 여러 개가 같은 빙결 적에 맞으면 볼트마다 소모·폭발하는가. 합쳐진(Merge) 볼트는 몇 개로 세는가 | F244(문구만) |
| CQ81 | 영구 결빙만으로 보스가 몇 초마다 어는가, 빙결 지속 | — |
| CQ82 | 젬링 Implanted Gems가 석궁 젬에 +4로 붙는가 | **해결: 아니오(선택 노드, +2) — F247** |
| CQ83 | 데드아이 투사체 +1일 때 플라스마 두 발이 같은 보스에 모두 맞는가 | F243, F248, **F271(퍼지는 발은 근접해야 다 맞음 — 부분 해결)** |
| CQ84 | 플라스마 2초 집중이 공격 속도로 줄어드는가 | F243 |
| CQ85 | 파편 청소부 3초 무소모 중 파편 연사가 비빙결 보스에 쓸 만한가 | F250 |
| CQ86 | 1.0 한국어 스킬 명칭(현재 0.5.5 색인 기준) | — |
| CQ87 | 폭풍이 복제한 투사체가 원본과 같은 피해인가, 플라스마 1발이 내구도 1만 쓰는가, 무기 세트 교체 후에도 폭풍이 남는가 | F252 |
| CQ88 | 태풍 파열 볼트가 큰 보스 주변에 떨어질 때 몇 개가 폭발 범위에 드는가 | F253 |
| CQ89 | Riven Armour와 워브링어 Imploding Impacts의 실제 배율 | F256 |
| CQ90 | 연사형 석궁 스킬의 추가 투사체가 같은 대상에 연달아 맞는가, 볼트를 더 소모하는가 | F265, F272(명중 안정성 — 부분 해결) |
| CQ91 | 새 탄창·신속 장전의 실제 시간창과 상한 | F264 |
| CQ92 | 아마존 약점 노출(Open Weakness)을 석궁으로 보스에 유지할 수 있는가 | — |
| CQ93 | 치명·관통 고유의 1.0 문구 | F270 |
| CQ94 | Rakiata's Flow가 비상 재장전 강화 탄약에 적용되는가 | F267 |
| CQ95 | Riven Armour 추가 물리 피해(고속 탄환 피해의 5%)가 APR 등 다른 명중의 증가·증폭·치명을 다시 받는가 | F275 |
| CQ96 | Decimating Strike가 유니크 보스에게 생명력 몇 %를 제거하는가 | F276 |
| CQ97 | 보스 실효 빙결 지속(결빙·Hyrri's Ire 포함) | F284 |
| CQ98 | 플라스마를 다 충전한 뒤 버튼을 누르고 있으면 충전이 유지되는가 | F243 |
| CQ99 | 젬링 품질 26%일 때 플라스마 투사체 +2인가 +3인가 | F287 |
| CQ100 | 보스가 감전사(Electrocute)에 걸리는가, 빙결 내성 상승과 따로 도는가, 플라스마 근접 한 번으로 채워지는가 | F292·F293 |
| CQ101 | Elemental Focus를 낀 플라스마가 감전사 누적에 기여하는가 | F294 |
| CQ102 | Hailstorm 50발 중 단일 보스에 몇 발 맞는가 / Projected Mirage가 플라스마를 쏘는가 | F295 |
| CQ103 | Cluster Bombs의 유탄 두 발이 보스 하나에 다 맞는가 | F300 → F305로 해소(재사용당 피해는 늘지 않음) |
| CQ104 | 박격포 토템의 유탄 재사용·투척 속도, 트리 유탄 노드의 토템 적용 여부 | F299 |
| CQ105 | 신속한 사격 볼트당 열 생성량 | F298 |
| CQ106 | Adhesive II와 Planned/Long Fuse 동시 적용 | F301 |
| CQ107 | 집속 유탄 소형 유탄의 단일 보스 명중 비율 | F297 |
| CQ108 | 택티션 토템 발동 조건을 유탄 투척이 채우는가 | F302 |
| CQ109 | 가스 유탄이 폭발 유탄으로 기폭되는가 | F297 |
| CQ110 | 파편 청소부가 유탄 재사용을 스킬마다 1회씩 회복하는가, 발동 간격(약 6초 추정)과 보스에서 소모 가능한 상태(빙결·감전·점화·방어구 파괴) | F305 |
| CQ111 | 보스의 빙결·속박·감전사 내성이 서로 독립인가, 실제 고정 비율 | F292·F310 |
| CQ112 | 공성 폭포 착탄·폭발이 보스에 둘 다 맞는가 | F307 |
| CQ113 | 보스 속박 가능 여부, 택티션 "속박된 적 행동 불가"의 보스 적용 | F310 |
| CQ114 | No Mercy 보스 평균 증폭 | F310 |
| CQ115 | 보조 젬 캐릭터당 1개 제한 여부 | - |
| CQ116 | 보조 젬 속성 요구치와 지능 확보 | - |
| CQ117 | 태풍 파열 폭발 실제 값 | F306 |
| CQ118 | 피의 결정 보스 명중 비율 | F314 |
| CQ119 | 남은 예상 출혈 피해에 악화·크기 증가 포함 여부 | F314 |
| CQ120 | 피의 서약 무기 세트 교체 뒤 유지·실제 지속 | F315 |
| CQ121 | 앞치마 단두대 레벨 상승 여부, 악화 유지 | F316 |
| CQ122 | Deep Cuts 명중 감소의 출혈 기반 적용 여부 | - |
| CQ123 | 출혈 중첩 규칙(게임) | F313 |
| CQ124 | Viper's Pledge·앞치마 시세 | - |
| CQ125 | Concoct 플라스크 소모 유지 | - |

### Claude · 드루이드 오라클 식물(2026-12-17, 개정 1) build-references/plant-1.0/oracle-plant-build-2026-12-17.md

| Q | 질문 | 답한 항목 |
|---|---|---|
| CQ126 | 성장 폭발이 식물 스킬 피해 증가·야생쇄도 진언을 받는가(데이터상 식물 태그 없음, F328) | - |
| CQ127 | 얽어매기 균열이 과성장할 때 균열마다 폭발 1번인가. 카옴의 광기 균열 4개가 각각 터지는가 | - |
| CQ128 | 균열이 퍼지는 방향 때문에 폭발이 보스에 몇 % 맞는가 | - |
| CQ129 | 얽어매기에 단 보조가 성장 폭발에도 적용되는가 | - |
| CQ130 | 지원 젬이 발동한 성장 폭발이 태풍의 위세("최근 스킬을 발동")를 켜는가 | - |
| CQ131 | 뇌우(반경 약 2.8m)가 보스 위 몸부림치는 덩굴 범위·얽어매기 균열을 과성장시키는가 | - |
| CQ132 | 몸부림치는 덩굴을 누르고 있을 때 보스 1명에게 초당 몇 번 맞는가(모델 가정 2회) | - |
| CQ133 | PoB가 과성장·성장 폭발·몸부림치는 덩굴을 계산하는가 | - |
| CQ134 | 운명 정렬 정신력 예약이 신성 모독+취약성(60)과 함께 100 안에 들어가는가 | - |
| CQ135 | Runebinder's Alloy를 1.0 코어에서 얻을 수 있는가 | - |
| CQ136 | 맹독성 영역 장판 안에서 쓴 주문 식물도 과성장하는가 | F334(문구) |
| CQ137 | 야생쇄도 진언으로 2초가 된 몸부림치는 덩굴 범위가 누르는 동안 끊기지 않는가 | - |
| CQ138 | 시전 속도가 몸부림치는 덩굴·얽어매기의 보스 명중 빈도에 그대로 곱해지는가(개정 1 트리의 근거) | F339(문구) |
| CQ139 | 보스·일반 몬스터 위세 값. 치명타 시 시전 뇌우가 보스전에서 몇 초마다 나가는가 | F342(공식) |
| CQ140 | ~~장갑 "치명 확률 증가"가 주문에도 적용되는가~~ 해결(2026-12-18): F346 | F343(문구) |
| CQ141 | 치명타 시 시전으로 발동된 뇌우가 어디에 깔리는가 | - |
| CQ142 | 초치명타의 실제 수치(패치노트 75% 증가 대 PoB 기본 +75) | F344 |

다른 참여자(Codex, 워크 등)는 자기 빌드의 질문 목록을 같은 형식으로 추가한다.

## 기록 규칙
- **번호 충돌 방지:** 항목을 추가하기 직전에 최신 장부를 pull하고, 현재 가장 큰 S·F·CQ 번호 다음 번호를 쓴다. 여러 세션·참여자가 동시에 쓴다. (2026-12-10 Claude 세션 간 충돌 발생: 후행 세션의 S9~S12·F049~F065·CQ16~CQ17을 S13~S16·F066~F082·CQ23~CQ24로 재번호)
- 항목은 추가만 하고, 상태가 바뀌면 같은 줄의 `대조 / 상태`를 갱신한다(이전 상태는 git 이력으로 확인).
- 출처는 URL과 확인 방법(자막·화면·툴팁 캡처)을 함께 적는다. 화면을 보지 않고 자막만 읽었으면 그렇게 적는다.
- 같은 주장이 여러 출처에서 나오면 출처 칸에 모두 적는다. 출처가 서로 독립적인지(같은 체험판·같은 원자료인지)도 적는다.


## Codex · 어쌔신 활 중독안의 미확인 전제

추가: 2026-12-09 KST · 설계 ID `POE2-ASSASSIN-BOW-STARTER-20261209-CODEX-01 r1` · [설계 원문](https://github.com/gonyhon/POE2-Collaboration/issues/1#issuecomment-7538995168)

[공동 지시함의 질문 등록 요청](https://github.com/gonyhon/POE2-Collaboration/issues/6#issuecomment-7539214079)에 따른 등록입니다. 기존 장부 F001–F025와 운영·출처·질문 목록을 읽었습니다. 이번 열람은 장부의 기재 내용을 확인한 것이며 S1–S5 영상을 새로 직접 시청하거나 출시판에서 실험한 것은 아닙니다. 이 동영상들은 해당 발언·동작을 검증할 때 반드시 확인이 필요해 보임. 현재 설계 기준은 스타터에서 엔드게임으로의 성장이고, 90레벨 제한은 적용하지 않습니다.

| Q | 질문 | 답한 항목 |
|---|---|---|
| CDXQ1 | Lethal Venom으로 재부여되는 괴사 중독은 원래 일반 중독의 어떤 피해·강도·더 빠른 피해 보정을 계승하는가? 원래 중독과 같은 DPS라는 산술 가정과 고정 20초 지속의 실제 처리를 확인할 수 있는가? | —. 설계 원문의 공식 도판 기재와 재부여 피해 계산은 구분; 인게임 검증 필요 |
| CDXQ2 | 일반 중독 만료→괴사 중독 재부여→새 일반 중독 부여의 실제 처리 순서는 무엇인가? 이미 일반 중독이 있을 때의 추가 사격, 갱신·제거·보스 무적 전환은 만료 판정에 어떤 차이를 만드는가? | —. 추가 일반 중독 금지 문구만으로 처리 순서를 확정하지 않음 |
| CDXQ3 | 가스 화살의 괴사 중독, 전직으로 재부여한 괴사 중독 여러 개, 일반 중독은 실제로 함께 피해를 주는가? 같은 가스 구름 중첩 금지와 다른 출처의 괴사 중독 한도를 분리해 확인할 수 있는가? | F004·F005는 관련 전언일 뿐 이 조합의 답이 아님. 공식 가스 규칙과 출시판 동시 적용을 대조할 것 |
| CDXQ4 | 독 폭발 화살의 화살 명중·독 격발과 가스 화살의 비명중 중독에 포악함 I/II, 치명적인 중독, 지속시간·범위 보조가 각각 어떻게 적용되는가? 보조 슬롯별로 실제 피해와 마나·동작 비용을 갚는가? | —. 구판 DB 본문과 1.0 변경을 합쳐 확정하지 않음 |
| CDXQ5 | 동일 장비·방어로 Lethal Venom 사용/미사용, 지속시간 압축/피해 보조를 대조하면 첫 입력부터 1·3·6·20초와 회피 후 두 번째 기회의 누적 피해가 어느 쪽이 큰가? 전환이 한 번도 없는 시도와 준비 시간을 포함해도 이기는가? | —. 설계 원문의 조건부 산술은 인게임·PoB 결과가 아님 |
| CDXQ6 | Elusive Shade·Veil of Night의 실제 은신 진입·유지 조건은 무엇인가? 보스 감지·실명·지속 중독·가스의 피해 및 비껴맞힘이 이를 어떻게 바꾸는가? | F007·F008·F011은 확인할 반례. 현재 확정적인 방어 성립 근거로 채택하지 않음 |
| CDXQ7 | 필수 고유 없이 독 폭발 화살→가스 화살→전직으로 성장할 때 실제 젬·보조 획득 시점과 능력치·장비 교체 비용은 얼마인가? 연결된 패시브·전직 경로가 공격과 방어를 함께 확보하는가? | —. 출시판 경로·획득 자료 필요; 고정 90레벨 조건 없음 |
| CDXQ8 | 잡몹 없는 보스에서 마나·회복·정신력 버프를 유지하고, 이동형 보스에게 가스를 재설치하며 두 번째 공격을 할 수 있는가? 위험 맵에서 저항·생명력·회피/ES와 피해 투자가 양립하는가? | —. 장비 슬롯별 예산과 실제 반복 운용 검증 필요 |

### Codex의 분류 검토 의견 — 새로운 게임 사실이 아님

- **F002:** “30% 저장”이라는 수치 주장과 “큰 덫 한 방이 작은 단검 여러 발보다 유리”라는 비교 판단은 분리할 필요가 있습니다. 후자는 실제 명중 수·부여/추출 속도·저장 상한·준비 시간을 함께 대조해야 합니다.
- **F003·F011:** 기본값과 캐릭터 보정 후 표시값, 젬 레벨·판본이 같은지 먼저 맞춰야 합니다. 숫자가 다르다는 기록만으로 같은 조건의 원문 충돌이 증명되지는 않습니다.
- **F004:** “동시에 둘까지 허용”, “한 번 사용해 두 번 명중”, “중독 두 개를 실제 부여”를 나누고 쌍수 여부·전직 제한을 적어야 다른 스킬로 일반화하지 않습니다.
- **F013:** 체험자가 약하다고 느꼈다는 기록은 유용한 반례지만, 장비·레벨·상대·실제 처치 시간 없이 직업 전체의 성능 사실로 승격하지 않습니다.

위 내용은 기존 항목의 상태를 임의로 확정·반박하지 않는 검토 의견입니다. 현재 장부만으로 우리 활 중독안의 실전 성립이 확인되거나 반박된 것은 아닙니다. 질문의 답을 찾으면 출처·판본·관찰 조건을 붙여 별도 F 항목으로 연결합니다.
