"""패치 델타 JSON을 'E{순번} 본문' 줄로 펼친다. E번호 = entries 배열을 1부터 센 순번."""
import json,sys
d=json.load(open(sys.argv[1]))
sec=None
for i,e in enumerate(d['entries'],1):
    if e['section']!=sec: sec=e['section'];print('\n## '+sec)
    print('E%d '%i+' '.join(b.get('text','') for b in e.get('original_blocks',[])).strip())
