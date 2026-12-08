'use strict';
const { DatabaseSync } = require('node:sqlite');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const reference = require('./release_query.cjs');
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
    result={version:'historical_mixed_sources',status:'HISTORICAL_NOT_1_0',meaning:'보존된 기존 자료. baseline 0.5·공식 고정 커밋·PoE2DB snapshot을 개별 출처로 구분한다. 공지 미언급은 1.0 동일 확인이 아니다.',rows:db.prepare(query).all(needle,limit,offset)};
  } else {
    const rows=db.prepare('select payload_json from notice_changes').all().map(x=>JSON.parse(x.payload_json));
    const meta=Object.fromEntries(db.prepare('select key,value from meta').all().map(x=>[x.key,JSON.parse(x.value)]));
    const contexts=Object.fromEntries(db.prepare('select pointer,payload_json from source_context').all().map(x=>[x.pointer,JSON.parse(x.payload_json)]));
    result=reference.search(rows,meta,contexts,terms.join(' '),{...opts,limit,offset});
  }
  db.close();
  if(opts.json)console.log(JSON.stringify(result,null,2));
  else if(opts.historical){console.log(result.status+'\n'+result.meaning);console.table(result.rows);}
  else console.log(reference.markdown(result,opts.stats));
} catch (e) { console.error(e.message);process.exitCode=2; }
