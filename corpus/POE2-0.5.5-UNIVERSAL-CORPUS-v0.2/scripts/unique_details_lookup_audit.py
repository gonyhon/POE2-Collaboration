"""상세 조회 검토용 보호 파일 해시. 조회/수집 자료를 수정하지 않는다."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[1]
AUDIT=ROOT/'docs/unique_reference/details_lookup'
def hashes():
    return {p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for d in ['raw','baseline','db','derived','collections','human_corpus','research'] for p in (ROOT/d).rglob('*') if p.is_file() and not p.name.endswith(('-shm','-wal'))}
def save(name,value):
    AUDIT.mkdir(parents=True,exist_ok=True);(AUDIT/name).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding='utf-8')
if __name__=='__main__':
    before=AUDIT/'protected_before.json'
    if not before.exists():save('protected_before.json',hashes())
    else:assert json.loads(before.read_text(encoding='utf-8'))==hashes()
    print('보호 해시 확보')
