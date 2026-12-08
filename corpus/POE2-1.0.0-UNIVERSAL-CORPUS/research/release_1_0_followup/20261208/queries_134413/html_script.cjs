'use strict';
// Python 경로와 같은 데이터 계약. 순수 저장 공지 조회이며 게임 값을 계산하지 않는다.
const short = r=>Object.fromEntries(['id','entity','original_text','source_pointer','parent','interpretation_status','correction_link'].map(k=>[k,r[k]??null]));
function match(r, query) {
 const q=query.trim().toLowerCase(); if(!q)return [{field:'all',mode:'all_records'}];
 const found=[];
 for(const k of ['id','source_pointer','original_text','section','entity','details_ko']) {
  const v=r[k]||'';if(v.toLowerCase().includes(q))found.push({field:k,mode:v.toLowerCase()===q?'exact':'substring',value:v,basis:['entity','details_ko'].includes(k)?'prior_index_label_or_summary':'stored_source_or_local_id'});
 }
 for(const v of r.aliases||[])if(v.toLowerCase().includes(q))found.push({field:'aliases',mode:v.toLowerCase()===q?'exact':'substring',value:v,basis:'legacy_alias_candidate_not_official_ko_name'});
 for(const c of r.historical_candidates||[])if(c.entity_id.toLowerCase().includes(q))found.push({field:'historical_candidate_id',mode:c.entity_id.toLowerCase()===q?'exact':'substring',value:c.entity_id,basis:c.scope});
 if(!found.length&&r.search_terms.includes(q))found.push({field:'context_or_legacy_search_terms',mode:'substring',basis:'parent_section_or_prior_index_candidate'});
 return found;
}
function search(rows, meta, contexts, query='', opts={}) {
 const filters=Object.fromEntries(['category','section','operation'].map(k=>[k,opts[k]??null]));
 const diagnostics=[];
 for(const [k,v] of Object.entries(filters)) {
  const allowed=[...new Set(rows.map(r=>r[k]).filter(v=>v!=null))].sort();
  if(v!==null&&!allowed.includes(v))diagnostics.push({filter:k,value:v,allowed});
 }
 let found=rows.map(r=>[r,match(r,query)]).filter(pair=>pair[1].length);
 const exact=found.filter(pair=>pair[1].some(e=>['id','source_pointer'].includes(e.field)&&e.mode==='exact'));
 if(exact.length)found=exact;
 const selected=diagnostics.length?[]:found.filter(([r])=>Object.entries(filters).every(([k,v])=>v===null||r[k]===v));
 const cmp=(a,b)=>a<b?-1:a>b?1:0;
 selected.sort(([a],[b])=>Number(a.section==='updated-patch-notes')-Number(b.section==='updated-patch-notes')||cmp(a.section,b.section)||(a.ordinal||0)-(b.ordinal||0)||cmp(a.id,b.id));
 const total=selected.length,offset=Number(opts.offset||0),limit=Number(opts.limit??30),shown=Math.min(limit,Math.max(0,total-offset));
 const data={version:'1.0.0',status:meta.status,corpus_status:'AUDITED_PARTIAL',search_status:diagnostics.length?'invalid_filter':total?'found':found.length?'filtered_out':'not_found',query,filters,total,matched_before_filters:found.length,offset,shown,omitted:total-shown,source:meta.source,diagnostics,
 meaning:'공식 공지에 기재된 변경층. 기존 자료는 유지하며 공지 미언급을 1.0 동일 확인으로 처리하지 않는다.',
 limitations:['출시 클라이언트·효과 전수·게임 적용 미검증.','분야·대상·변경 유형·일부 한국어 별칭은 기존 색인 후보다.','과거 자동 수치와 요약은 legacy_index에 보존되며 확정 수치로 승격하지 않는다.','한국어 검색은 확보된 별칭·대표 요약 범위이며 전체 번역이 아니다.'],rows:[]};
 if(opts.stats) {
  data.counts_by_category={};for(const [r] of selected)data.counts_by_category[r.category]=(data.counts_by_category[r.category]||0)+1;
  data.notice_rows=selected.filter(([r])=>r.ordinal!=null).length;data.context_rows=total-data.notice_rows;
 }
 const byId=Object.fromEntries(rows.map(r=>[r.id,r]));
 data.rows=selected.slice(offset,offset+limit).map(([r,e])=>({...r,match_evidence:e,
  parent_context:r.ancestor_ids.map(id=>short(byId[id])),nested_items:rows.filter(c=>c.ancestor_ids.includes(r.id)).map(short),
  section_context:r.context_pointers.map(p=>contexts[p]),related_corrections:rows.filter(c=>c.target===r.id).map(short)}));
 return data;
}
function markdown(data,stats=false) {
 const esc=v=>String(v??'').replace(/[\\`*_{}\[\]<>|#]/g,'\\$&');
 const out=['# PoE2 1.0.0 공식 공지 변경층 조회','',data.meaning,`상태: ${data.search_status} · 전체 ${data.total} · 표시 ${data.shown} · 생략 ${data.omitted} · AUDITED_PARTIAL`,
 '버전 근거: official_notice_labeled_1.0.0 · 출시 클라이언트 UNVERIFIED',`수집 UTC: ${data.source.collected_at_utc}`,''];
 if(data.search_status!=='found')out.push({invalid_filter:'잘못된 필터 값입니다.',filtered_out:'현재 필터에 해당하는 결과가 없습니다.',not_found:'저장 공지에서 검색어를 찾지 못했습니다. 게임상 부재나 변경 없음의 근거가 아닙니다.'}[data.search_status]);
 for(const d of data.diagnostics)out.push('진단: '+esc(JSON.stringify(d)));
 if(stats){out.push('분야별 공지 행·안내 집계(고유 게임 항목 수 아님):','');for(const [k,v] of Object.entries(data.counts_by_category))out.push(`- ${k}: ${v}`);return out.join('\n');}
 for(const r of data.rows) {
  out.push('',`## ${esc(r.entity||r.id)}`,'',`공지 행 ID: ${r.id} · 분야/유형(색인 후보): ${r.category}/${r.operation}`,
   '검색 근거: '+r.match_evidence.map(e=>`${e.field} (${e.mode}, ${e.basis||'전체'})`).join(', '));
  for(const p of r.parent_context)out.push('',`상위 조건 ${p.id}: ${esc(p.original_text)}`);
  if(r.details_ko)out.push('',(r.interpretation_status.startsWith('representative')?'대표 원문 대조 요약':'기존 한국어 요약(이번 전수 재검증 대상 아님)')+': '+esc(r.details_ko));
  if(r.source_name_change)out.push('',`원문 개명: ${esc(r.source_name_change.previous_name)} → ${esc(r.source_name_change.announced_name)} (${r.source_name_change.status}; 기존 레코드 자동 병합 없음)`);
  for(const issue of r.source_issues||[])out.push('','원문 확인 필요: '+esc(issue.meaning_ko));
  for(const c of r.historical_candidates||[])out.push('',`기존 자료 이름 대응 후보: ${c.dataset} / ${c.entity_id} · ${esc(c.name)} · ${c.source_layer}`,`근거: ${c.source_path}:${c.source_csv_line} · 후보 ${c.status}. 1.0 내부 ID·값 승계 미확정. --historical로 기존 자료를 별도 조회한다.`);
  out.push('','공식 영문 원문:','',esc(r.original_text));
  for(const c of r.nested_items)out.push('',`중첩 원문 ${c.id}: ${esc(c.original_text)}`);
  for(const c of r.section_context)if(c.text)out.push('',`절의 별도 안내 (${c.pointer}): ${esc(c.text)}`);
  if(r.correction_link)out.push('',`정정의 본문 연결 후보: ${r.correction_link.target_id} (재적용하지 않음)`);
  for(const c of r.related_corrections)out.push('',`관련 정정 후보 ${c.id}: ${esc(c.original_text)}`);
  out.push('',`[공식 게시물](${r.source_url}) · 절: ${r.section}`,`로컬 원문: ${r.source.path}`,`JSON pointer: ${r.source_pointer}`,`SHA-256: ${r.source.sha256}`,'게임 내부 ID·효과 동일성 미확정. 삭제/획득 제한은 원문 조건을 확인한다.');
 }
 out.push('','한계: 출시 클라이언트·전체 트리·태그/호환성·게임 적용 미검증. 과거 값으로 자동 보충하지 않는다.');
 return out.join('\n');
}
const reference={search,markdown};

const $=id=>document.getElementById(id), data=JSON.parse($('data').textContent);
function option(id,value,label){const o=document.createElement('option');o.value=value;o.textContent=label;$(id).append(o);}
for(const k of ['category','operation']){option(k,'','전체 '+(k==='category'?'분야':'변경 유형'));for(const v of [...new Set(data.rows.map(r=>r[k]))].sort())option(k,v,v);}
let offset=0;
function render(){
 const result=reference.search(data.rows,data.meta,data.contexts,$('query').value,{category:$('category').value||null,operation:$('operation').value||null,offset,limit:40});
 $('counts').textContent=`상태 ${result.search_status} · 전체 ${result.total} · 표시 ${result.shown} · 생략 ${result.omitted} (고유 게임 항목 수 아님)`;
 $('prev').disabled=offset===0;$('next').disabled=offset+40>=result.total;
 $('rows').replaceChildren(...result.rows.map(r=>{const article=document.createElement('article'),pre=document.createElement('pre');
 pre.textContent=reference.markdown({...result,rows:[r]}).split('\n').slice(7).join('\n');article.append(pre);
 const a=document.createElement('a');a.href=r.source.path;a.textContent='저장 공식 원본 JSON 열기 · pointer '+r.source_pointer;article.append(a);return article;}));
}
for(const id of ['query','category','operation'])$(id).addEventListener(id==='query'?'input':'change',()=>{offset=0;render();});
$('prev').addEventListener('click',()=>{offset=Math.max(0,offset-40);render();});$('next').addEventListener('click',()=>{offset+=40;render();});render();
