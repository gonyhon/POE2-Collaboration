# 코퍼스 시작점

두 로컬 판본을 서로 분리해 복사한 스냅샷입니다. 원본 폴더는 변경하거나 삭제하지 않았습니다.

## 먼저 읽기

1. [1.0 공지 변경층 안내](POE2-1.0.0-UNIVERSAL-CORPUS/README_1.0.0.md)
2. [조회 방법](POE2-1.0.0-UNIVERSAL-CORPUS/docs/release_1_0/README.md)
3. [확인 범위와 공백](POE2-1.0.0-UNIVERSAL-CORPUS/docs/release_1_0/REPORT.md)
4. [전체 상태](POE2-1.0.0-UNIVERSAL-CORPUS/STATUS.md)
5. [역사 판본 0.5.5](POE2-0.5.5-UNIVERSAL-CORPUS-v0.2/README.md)

폴더명 1.0.0은 게임 전체의 1.0 검증 완료를 뜻하지 않습니다. 원문 안내의 `AUDITED_PARTIAL`을 유지합니다. 기존 0.5.5 자료, 판본 미확인 PoE2DB 기록, 1.0 공식 공지 변경층을 구분하세요. 이번 작업은 파일 이전·무결성 검증이며 게임 내용의 재검증이 아닙니다.

## 분야별 입구

- [젬](POE2-1.0.0-UNIVERSAL-CORPUS/human_corpus/gem_reference/README.md)
- [보조젬 호환 관계](POE2-1.0.0-UNIVERSAL-CORPUS/docs/supported_by_lookup/README.md)
- [고유 아이템](POE2-1.0.0-UNIVERSAL-CORPUS/docs/unique_reference/README.md)
- [속성](POE2-1.0.0-UNIVERSAL-CORPUS/docs/modifier_reference/README.md)
- [베이스 아이템](POE2-1.0.0-UNIVERSAL-CORPUS/docs/base_items/README.md)
- [패시브](POE2-1.0.0-UNIVERSAL-CORPUS/docs/korean_passives/README.md)
- [캐릭터 조회](POE2-1.0.0-UNIVERSAL-CORPUS/docs/character_lookup/README.md)

## 전체 데이터 사용

10MiB 이상 파일만 `.gz`로 무손실 압축했습니다. 나머지 문서·JSON·검색 코드와 원문 스냅샷은 기존 상대경로를 유지합니다. 검색 CLI를 실행하려면 먼저 복원하세요. 압축 파일이 가리키는 기존 링크는 복원 후 원래 파일명으로 다시 동작합니다.

저장소 전체를 clone하거나 Code → Download ZIP으로 받은 뒤 Node.js 22 이상에서:

```sh
node scripts/restore-corpus.mjs --verify
node scripts/restore-corpus.mjs restored-corpus
```

첫 명령은 모든 저장 파일과 압축 해제한 원문을 SHA-256으로 검증합니다. 둘째 명령은 비어 있는 새 폴더에 두 판본을 복원합니다. 원본이나 기존 폴더를 덮어쓰지 않습니다. 복원된 각 판본의 README에 따라 조회합니다.

## 보존·제외·출처

[MANIFEST.json](MANIFEST.json)에 모든 포함 파일의 원래 경로·크기·SHA-256, 저장 경로·크기·SHA-256과 압축 여부를 기록했습니다. Python 실행 캐시와 빈 SQLite WAL·공유메모리 파일만 제외하고 목록을 남겼습니다. 휴로팜이나 별도 PoB 앱 폴더는 포함하지 않았습니다.

자료 안의 출처 URL과 기존 표기를 보존합니다. 제3자 원문·데이터의 권리는 해당 권리자에게 있으며 이번 업로드로 별도의 오픈소스 라이선스를 부여하지 않습니다. 로컬 상위 안내에서 일괄 재배포 허가 문구는 확인되지 않았습니다. 자료의 추가 배포·상업적 이용 허가를 검증한 것으로 해석하지 마세요.
