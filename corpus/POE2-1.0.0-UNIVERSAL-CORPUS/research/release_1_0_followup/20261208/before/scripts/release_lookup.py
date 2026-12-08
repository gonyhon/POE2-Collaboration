"""Python query bridge for the official-notes index; no 0.5.5 data fallback."""
import argparse
import json
import sqlite3
from pathlib import Path

def main(argv=None):
    p=argparse.ArgumentParser(description="PoE2 1.0.0 patch-notes index; release data unverified")
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--category")
    p.add_argument("--section")
    p.add_argument("--operation")
    p.add_argument("--limit",type=int,default=30)
    p.add_argument("--offset",type=int,default=0)
    p.add_argument("--output",type=Path)
    p.add_argument("--stats",action="store_true")
    p.add_argument("--json",action="store_true")
    a=p.parse_args(argv)
    if not 1<=a.limit<=2500 or a.offset<0:p.error("limit 1–2500 and offset >= 0 required")
    file=Path(__file__).resolve().parents[1]/'db'/'poe2_1_0_0_reference.sqlite'
    with sqlite3.connect(file.as_uri()+'?mode=ro&immutable=1',uri=True) as db:
        if a.stats:
            data=[dict(category=c,rows=n) for c,n in db.execute("select category,count(*) from notice_changes where ordinal is not null group by category")]
            total=None
        else:
            filters=["instr(lower(search_terms),?)>0"]; params=[a.query.lower().strip()]
            for name in ('category','section','operation'):
                val=getattr(a,name)
                if val:filters.append(name+'=?');params.append(val)
            where=' and '.join(filters)
            data=[json.loads(x[0]) for x in db.execute("select payload_json from notice_changes where "+where+" order by section,ordinal limit ? offset ?",[ *params,a.limit,a.offset])]
            total=db.execute("select count(*) from notice_changes where "+where,params).fetchone()[0]
    if a.json:
        result=json.dumps({'version':'1.0.0','status':'OFFICIAL_NOTES_INDEXED_RELEASE_CLIENT_PENDING','total':total,'rows':data},ensure_ascii=False,indent=2)
    else:
        result='PoE2 1.0.0 공식 공지 색인 | 발표 사항, 출시 클라이언트 미검증\n'
        for row in data:
            if a.stats:result+=f"{row['category']}  {row['rows']}\n";continue
            result+=f"\n{row['category']} / {row['operation']} / {row['entity'] or '대상 검토 필요'} ({row['id']})\n"
            result+=(row['details_ko'] or '자동 색인, 세부 검토 필요')+'\n'+row['source_url']+'\n'
        if not data:result+='공식 공지 색인에 결과가 없습니다. 변경 없음으로 판정하지 않습니다.'
    if a.output:a.output.write_text(result,encoding='utf-8')
    else:print(result)
if __name__=='__main__':main()
