'use strict';
const { DatabaseSync } = require('node:sqlite');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const root = path.resolve(__dirname, '..');
const args = process.argv.slice(2);
const opts = { limit:30, offset:0 };
const terms = [];
try {
  for (let i=0;i<args.length;i++) {
    const a=args[i];
    if (a==='--help') {
      console.log('node scripts/search_release.cjs [검색어] [--category 분야] [--section 절ID] [--operation added] [--limit 30] [--offset 0] [--stats] [--historical] [--json]');
      process.exit(0);
    }
    if (['--json','--stats','--historical'].includes(a)) {opts[a.slice(2)]=true; continue;}
    if (['--category','--section','--operation','--limit','--offset'].includes(a)) {
      if (i+1>=args.length||args[i+1].startsWith('--')) throw Error(a+' 값이 필요합니다.');
      opts[a.slice(2)]=args[++i];continue;
    }
    if (a.startsWith('--')) throw Error('지원하지 않는 옵션: '+a);
    terms.push(a);
  }
  const limit=Number(opts.limit),offset=Number(opts.offset);
  if(!Number.isSafeInteger(limit)||limit<1||limit>2500||!Number.isSafeInteger(offset)||offset<0)throw Error('limit 1–2500, offset 0 이상이 필요합니다.');
  const needle=terms.join(' ').toLowerCase().trim();
  const file=path.join(root,'db',opts.historical?'poe2_0_5_5_reference.sqlite':'poe2_1_0_0_reference.sqlite');
  const db=new DatabaseSync(pathToFileURL(file).href+'?mode=ro&immutable=1',{readOnly:true});
  let result;
  if (opts.historical) {
    if(opts.stats||opts.category||opts.section||opts.operation) throw Error('이전 버전 조회에는 분야·절·유형·집계 옵션을 사용할 수 없습니다.');
    const query="select dataset,entity_id,name,category,tier,attribute,source_layer from entities where instr(lower(coalesce(name,'')||' '||coalesce(entity_id,'')),?)>0 order by dataset,lower(coalesce(name,'')) limit ? offset ?";
    result={version:'0.5.5',status:'HISTORICAL_NOT_1_0',rows:db.prepare(query).all(needle,limit,offset)};
  } else if (opts.stats) {
    result={version:'1.0.0',status:'OFFICIAL_NOTES_INDEXED_RELEASE_CLIENT_PENDING',rows:db.prepare('select category,count(*) as rows from notice_changes where ordinal is not null group by category order by category').all()};
  } else {
    const q=["instr(lower(search_terms),?)>0"], p=[needle];
    for(const key of ['category','section','operation'])if(opts[key]){q.push(key+'=?');p.push(opts[key]);}
    const where=q.join(' AND ');
    const total=db.prepare('select count(*) as n from notice_changes where '+where).get(...p).n;
    const query='select payload_json from notice_changes where '+where+" order by case when section='updated-patch-notes' then 1 else 0 end, section, ordinal limit ? offset ?";
    const rows=db.prepare(query).all(...p,limit,offset).map(x=>JSON.parse(x.payload_json));
    result={version:'1.0.0',status:'OFFICIAL_NOTES_INDEXED_RELEASE_CLIENT_PENDING',total,offset,rows};
  }
  db.close();
  if(opts.json)console.log(JSON.stringify(result,null,2));
  else if(opts.stats||opts.historical){console.log(result.status);console.table(result.rows);}
  else {
    console.log('PoE2 '+result.version+' 공식 공지 색인 — 출시 클라이언트 미검증; '+result.total+'건');
    if(!result.total)console.log('해당 변경 기록 없음. 변경이 없거나 해당 기능이 없다는 뜻이 아닙니다.');
    for(const r of result.rows){
      console.log('\n['+r.category+'/'+r.operation+'] '+(r.entity||'대상 식별 검토 필요')+' — '+r.id);
      if(r.details_ko)console.log(r.details_ko);
      else {
        const ms=r.metrics.map(m=>m.field+': '+m.old.join(', ')+' → '+m.new.join(', ')).join(' / ');
        console.log('자동 색인, 세부 확인 필요'+(ms?' | 수치 후보: '+ms:r.terms.length?' | '+r.terms.join(', '):''));
      }
      console.log(r.source_url);
    }
  }
} catch (e) { console.error(e.message);process.exitCode=2; }
