# 전수 확장안과 남겨둘 공백

이번 파일럿은 저장 대표 입력만 정규화했다. 이 문서는 다음 구현 제안이며 수집을 실행하거나 조회에 통합하지 않는다. **AUDITED_PARTIAL**.

1. **출처 단위 확장:** 선행 후보 목록의 class 페이지를 대상으로 수집 승인을 받은 뒤 별도 collection에 저장한다. URL 요청 중복만 제거하고 class/category/언어/행 위치·원래 context·빈 배열을 유지한다. 과거 flat export 경로를 추측해 사용하지 않는다.
2. **파서 범위:** 모든 Name을 ID로 취급하지 않는다. 이번에 의미를 미확정으로 둔 desecrated/breach 계통은 실제 정의를 추가 확인해야 한다. 새로운 category는 raw 보존 및 해석 미지원으로 남긴다. JSON 외 JS 계산식이 등장하면 실행하지 않고 해당 출처를 파싱 미지원으로 기록한다.
3. **식별 근거:** Code·query·Metadata를 각각 보존하고 충돌 검사를 수행한다. 상대 Name만 일치하는 관계는 후보로 남긴다. 정상 관계와 미확정/다중 후보를 같은 확정 목록에 섞지 않는다. source ordinal과 로컬 row ID는 게임 ID가 아니다.
4. **언어 대응:** 실제 언어 전환 링크로 페이지를 먼저 연결한다. 표현 대응은 독립 명시 ID와 동일 category/아이템 맥락을 검증하고 N:M을 보존한다. 한국어/영어 문장과 stat의 개별 대응은 별도 번역 정의가 없으면 확정하지 않는다.
5. **특수 계통:** Essence의 class별 명시 Code 관계를 유지한다. 상세 표에 ID가 없는 행에 다른 class의 ID를 복사하지 않는다. Alloy와 Essence를 분리한다. Rune/Soul Core는 Metadata와 category/target 기반으로 일반/Bonded 배열을 유지하며, mod ID 관계가 없으면 만들지 않는다.
6. **구조화 export:** 번역·token·handler의 원문 조건과 참조 무결성을 먼저 검증한다. 이번에 사용한 export와 다른 파일의 버전/생성 일치를 가정하지 않는다. 누락 handler·중복 번역 후보·미지원 토큰은 오류 또는 미확정으로 남긴다. 별도 승인이 없는 번역 엔진·확률 계산은 구현하지 않는다.
7. **원시 수치 공백:** augments의 stats는 id/local만 보유한다. StatsValues/BondedStatsValues를 확보할 공식적 원본 또는 검증된 export 보강이 필요하다. 표시 문자열을 역산해 원시 값으로 기록하지 않는다. limit/required_level 부재와 0을 구분한다.
8. **버전·검증:** 수집 시각, 원본 SHA-256, source_listed, ID/Metadata 문자열 일치, 효과 동일성, 버전 동일성, 인게임 검증을 계속 별도 상태로 둔다. master 코드 스냅샷만으로 export 생성 커밋을 확정하지 않는다. HTTP 403은 실패로 보존하며 접근 통제를 우회하지 않는다.
9. **통합 전 검증:** 모든 category 행 재조립 일치, 빈 배열/미대응 행의 설명, 원본 관계 보존, 같은 이름의 복수 ID, 다중 후보·충돌·누락 격리 입력, target 자료형, 일반/Bonded 분리, 문구/stat 순서의 잘못된 확정 방지, 재실행 동일성 및 기존 보호 해시 검사를 수행한다. 운영 DB와 기존 조회 통합은 별도 검토 후 진행한다.
