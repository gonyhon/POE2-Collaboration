"""저장 대표 출처만 검산. 네트워크·운영 데이터 쓰기 없음."""
import sys,json,re,html,hashlib
from pathlib import Path
from collections import Counter
from urllib.parse import urljoin,urldefrag,unquote
P=Path(__file__).resolve().parent
ROOT=P.parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from unique_details_lookup_audit import hashes
def save(name,obj):
    (P/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf-8')
manifest=json.loads((P/'manifest.json').read_text(encoding='utf-8'))
def source(url):return next(r for r in manifest if r['url']==url)
def text(url):return (P/source(url)['path']).read_text(encoding='utf-8')
def load(url):return json.loads(text(url))
def clean(s):return html.unescape(re.sub('<[^>]*>','',s))
def links(url):
    return [dict(href=html.unescape(h),url=urljoin(url,html.unescape(h)),text=clean(t),character_offset=m.start()) for m in re.finditer(r'<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',text(url),re.S) for h,t in [m.groups()]]
def view(url):return json.JSONDecoder().raw_decode(text(url).split('new ModsView(',1)[1])[0]
def tables(url):
    return [dict(table_index=i,character_offset=m.start(),html=m.group(),text=clean(m.group())) for i,m in enumerate(re.finditer(r'<table\b.*?</table>',text(url),re.S))]

mods=json.loads((ROOT/'raw/repoe/mods.min.json').read_text(encoding='utf-8'))
runes=json.loads((ROOT/'raw/gemling_table/runes.json').read_text(encoding='utf-8'))
corrupt=json.loads((ROOT/'raw/gemling_table/corruptions.json').read_text(encoding='utf-8'))
kr='https://poe2db.tw/kr/Rings';en='https://poe2db.tw/us/Rings'
views={kr:view(kr),en:view(en)}
samples=[]
for category,i in [('normal',0),('normal',63),('normal',84),('normal',92),('essence',0),('corrupted',0)]:
    a=views[kr][category][i]
    explicit=a.get('Code') or (unquote(a['hover']).split('Data\\Mods/',1)[1] if 'Data%5CMods%2F' in a.get('hover','') else None)
    # 같은 순번은 관측 위치일 뿐 언어 대응 확정 근거가 아니다.
    b=views[en][category][i]
    def mid(r):return r.get('Code') or (unquote(r['hover']).split('Data\\Mods/',1)[1] if 'Data%5CMods%2F' in r.get('hover','') else (r.get('Name') if category=='corrupted' else None))
    en_matches=[(j,r) for j,r in enumerate(views[en][category]) if explicit and mid(r)==explicit]
    candidates=[key for key,r in mods.items() if r.get('name')==b.get('Name') and r.get('name')]
    samples.append(dict(category=category,pointer=f'ModsView/{category}/{i}',kr_source=source(kr),kr=a,
        english_same_position_observation=b,english_same_position_pointer=f'ModsView/{category}/{i}',en_source=source(en),
        explicit_id=explicit,english_explicit_id_rows=[dict(pointer=f'ModsView/{category}/{j}',value=r) for j,r in en_matches],
        language_link_status='explicit_id_in_both' if en_matches else 'candidate_only_no_shared_row_id',
        corpus_link_status='exact_id_present_version_effect_unconfirmed' if explicit in mods else 'unconfirmed',
        corpus_value=mods.get(explicit),name_only_candidates=candidates,name_only_candidate_records={key:mods[key] for key in candidates},
        limitation='동일 순번·이름·수치로 대응 확정하지 않음. Name 필드는 분류마다 의미가 다름.'))
details=[]
augurl='https://repoe-fork.github.io/poe2/augments.min.json';aug=load(augurl)
for slug,metadata in [('Iron_Rune','Metadata/Items/SoulCores/RuneEnhance'),('Quipolatls_Soul_Core_of_Flow','Metadata/Items/SoulCores/SoulCoreSpecial5'),('Lesser_Essence_of_the_Body','Metadata/Items/Currency/CurrencyLesserEssenceLife')]:
    pair=[]
    for lang in ['kr','us']:
        url=f'https://poe2db.tw/{lang}/{slug}'
        assert metadata in text(url)
        pair.append(dict(source=source(url),tables=tables(url),language_links=[a for a in links(url) if '/us/'+slug in a['url'] or '/kr/'+slug in a['url']],
            metadata=metadata,metadata_offset=text(url).index(metadata)))
    details.append(dict(slug=slug,language_pair=pair,language_status='site_language_link_and_same_Metadata',
        augment_value=aug.get(metadata),augment_source=source(augurl),augment_pointer='/'+metadata.replace('/','~1'),
        corpus_base_present=metadata in json.loads((ROOT/'raw/repoe/base_items.min.json').read_text(encoding='utf-8')),
        limitation='Metadata 문자열 연결. 출처 간 버전·효과 동일성은 미확정. mod ID 관계를 만들지 않음.'))
trurl='https://repoe-fork.github.io/poe2/stat_translations/stat_descriptions.min.json';tr=load(trurl)
statids={'additional_strength','base_maximum_life','local_physical_damage_+%','skill_effect_duration_+%','base_cooldown_speed_+%'}
translations=[dict(pointer=f'/{i}',value=r) for i,r in enumerate(tr) if set(r['ids'])&statids]
fileurl='https://repoe-fork.github.io/poe2/stats_by_file.min.json';sf=load(fileurl)
tokens=[dict(key=k,value=v) for k,v in sf.items() if any(t.get('stat')=='additional_strength' for t in v.get('tokens',[]))]
start='https://poe2db.tw/kr/Modifiers'
candidates=[a for a in links(start) if '#ModifiersCalc' in a['url']]
# URL 요청 중복만 제거하고 앵커/출처 위치는 유지한다.
candidate_pages=sorted({urldefrag(a['url'])[0] for a in candidates})
save('candidates.json',dict(status='미수집 후보',class_links=candidates,unique_page_urls=candidate_pages,
    special_index_urls=['https://poe2db.tw/kr/Essence','https://poe2db.tw/kr/Rune','https://poe2db.tw/kr/Soul_Core'],
    policy='목록 컨테이너를 먼저 식별하여 아이템 링크만 추출. 이름·문구로 중복 제거하지 않음. 각 분류·언어·Metadata·출처 행 유지.'))
save('evidence.json',dict(status='AUDITED_PARTIAL',samples=samples,details=details,
    translations=dict(source=source(trurl),rows=len(tr),keys=dict(Counter(k for row in tr for k in row)),representatives=translations),
    stats_by_file=dict(source=source(fileurl),rows=len(sf),representatives=tokens),
    augments=dict(source=source(augurl),rows=len(aug),types=dict(Counter(x.get('type_id') for x in aug.values()))),
    ring_counts={k:len(v) for k,v in views[kr].items() if isinstance(v,list)},
    local=dict(mods=len(mods),runes=len(runes['items']),rune_types=dict(Counter(x['type'] for x in runes['items'])),
        corruption_rows=sum(len(x) for x in corrupt['by_item_class'].values()),corruption_ids=len({r['mod_id'] for rs in corrupt['by_item_class'].values() for r in rs}),
        essence_generation=sum(r['generation_type']=='essence' for r in mods.values()),essence_only=sum(r['is_essence_only'] for r in mods.values()),
        rune_baseline_examples=[dict(pointer=f'/items/{i}',value=r) for i,r in enumerate(runes['items']) if r['name'] in ['Iron Rune',"Quipolatl's Soul Core of Flow"]]),
    version=dict(repoe_index_claim='PoE2 version 4.5.5.2',claim_source=source('https://repoe-fork.github.io/poe2/'),data_version_status='version_unconfirmed',reason='인덱스 표기를 게임 0.5.5 인증 또는 개별 export와의 불변 결합으로 해석하지 않음.')))
for r in manifest:
    assert hashlib.sha256((P/r['path']).read_bytes()).hexdigest()==r['sha256']
    assert (P/r['path']).stat().st_size==r['bytes']
before=json.loads((P/'protected_before.json').read_text(encoding='utf-8'))
after={k:v for k,v in hashes().items() if not k.startswith('research/modifier_source_probe/')}
assert before==after
save('protected_after.json',after)
summary=dict(status='PASS',corpus_status='AUDITED_PARTIAL',source_responses=dict(Counter(str(r['status']) for r in manifest)),
    source_files=len(manifest),protected_files=len(before),protected_unchanged=True,class_candidate_pages=len(candidate_pages),
    samples=len(samples),item_language_pairs=len(details),python=sys.executable,
    command=[sys.executable,'-X','utf8','-B','research/modifier_source_probe/analyze.py'],exit_code=0)
save('validation.json',summary);print(json.dumps(summary,ensure_ascii=False))
