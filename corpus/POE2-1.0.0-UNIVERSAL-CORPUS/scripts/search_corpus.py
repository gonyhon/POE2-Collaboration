#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "db" / "poe2_0_5_5_reference.sqlite"

def short(s, n=500):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[:n-1] + "…"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("query")
    ap.add_argument('--jewel-baseline',action='store_true',help='저장 0.5 Jewels의 cluster·crafted_mods·timeless 하위 원문 조회')
    ap.add_argument('--base-items',action='store_true',help='저장 한국어 Base Items 통합 이름·Metadata·출처 행 조회')
    ap.add_argument('--base-snapshot',help='--base-items의 별도 저장 snapshot 선택 (기본 20260919)')
    ap.add_argument('--base-category',help='--base-items의 출처 분류 slug 필터')
    ap.add_argument('--mace-bases',action='store_true',help='저장 한손 철퇴 이름·Metadata·출처 ID 조회')
    ap.add_argument('--liquid-recipes',action='store_true',help='저장 한국어 목걸이 주입 레시피: 결과 이름·URL·출처 행 ID 조회')
    ap.add_argument('--augments',action='store_true',help='저장 augment Metadata·확보된 이름으로 일반/Bonded 대상·효과 조회')
    ap.add_argument('--korean-passives',action='store_true',help='별도 저장 한국어 트리 이름·효과·식별자 조회')
    ap.add_argument('--passive-snapshot',help='한국어 패시브/Character 인접 조회의 한국어 수집분 선택 (기본 20260918)')
    ap.add_argument("--dataset")
    ap.add_argument("--mods", action="store_true")
    ap.add_argument("--modifiers", action="store_true", help="저장 Modifiers 정규화 자료 읽기 전용 조회")
    ap.add_argument("--korean-pages", action="store_true", help="--modifiers: 저장 한국어 페이지 출처 행을 독립 조회")
    ap.add_argument("--page", help="--korean-pages의 정확한 페이지 URL/slug/page_id 필터")
    ap.add_argument("--category", help="--korean-pages의 원래 category 필터 (같은 행에서 page와 AND)")
    ap.add_argument("--base-id", help="Modifiers의 정확한 Metadata base ID")
    ap.add_argument("--item-class", help="Modifiers의 item class 내부 키 또는 표시명")
    ap.add_argument("--generation-type", help="Modifiers generation type 필터")
    ap.add_argument("--domain", help="Modifiers domain 필터")
    ap.add_argument("--limit", type=int, default=30)
    ap.add_argument("--gems", action="store_true", help="현재 정규화 젬 원문 조회")
    ap.add_argument("--uniques", action="store_true", help="저장 고유 아이템 snapshot 원문 조회")
    ap.add_argument("--details", action="store_true", help="--uniques에 저장된 추가 live 상세 자료를 별도 표시")
    ap.add_argument("--json", action="store_true", help="조회 결과 JSON 출력")
    ap.add_argument("--baseline", action="store_true", help="0.5 baseline 보충 자료 별도 표시")
    ap.add_argument("--output", type=Path, help="조회 결과를 UTF-8 파일로 저장")
    ap.add_argument('--character',action='store_true',help='공식 클래스·전직·패시브와 저장 한국어 상세 읽기 전용 조회')
    ap.add_argument('--character-neighbors',action='store_true',help='--character: 정확한 /nodes/key의 원문 out/in/edges 1단계 조회')
    ap.add_argument('--character-search',default='identity',help='identity: 기존 이름/ID 검색, stats: 공식 표시 문구만 검색')
    ap.add_argument('--character-scope',help='원문 구조 분류: all/general/ascendancy/root/override')
    ap.add_argument('--character-flag',action='append',help='명시 true 플래그: isNotable/isKeystone/isJewelSocket; 반복 시 AND')
    ap.add_argument('--character-kind',default='all',help='Character 범위: all/classes/ascendancies/passives')
    ap.add_argument('--character-class',help='공식 클래스 이름·pointer·출처 배열 위치 필터')
    ap.add_argument('--character-ascendancy',help='공식 전직 ID·이름·pointer 필터 (미선언 ID 포함)')
    ap.add_argument('--character-extra-limit',type=int,default=3,help='추가 팝업/페이지 맥락 표시 수; 본 표현·상태·오류는 생략하지 않음')
    from supported_by_lookup import add_arguments, validate_arguments
    add_arguments(ap)
    args = ap.parse_args()
    if args.jewel_baseline:
        defaults={a.dest:ap.get_default(a.dest) for a in ap._actions}
        allowed={'query','jewel_baseline','limit','json','output'}
        if args.limit<1 or any(v!=defaults.get(k) for k,v in vars(args).items() if k not in allowed):
            ap.error('--jewel-baseline은 다른 분야·필터와 분리하며 양수 --limit이 필요합니다.')
        from jewel_reference import query as jewel_query
        result=jewel_query(args.query,args.limit,args.json)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if args.korean_pages and not args.modifiers:ap.error('--korean-pages는 --modifiers와 함께 사용하세요.')
    if (args.page is not None or args.category is not None) and not args.korean_pages:ap.error('--page/--category는 --modifiers --korean-pages와 함께 사용하세요.')
    if args.korean_pages and any([args.base_id,args.item_class,args.generation_type,args.domain,args.baseline]):ap.error('한국어 페이지 조회는 base/class/generation/domain 및 --baseline과 분리됩니다.')
    if args.details and not args.uniques: ap.error('--details는 --uniques와 함께 사용하세요.')
    direction=validate_arguments(ap,args)
    if (args.base_category or args.base_snapshot) and not args.base_items:ap.error('--base-category는 --base-items와 함께 사용하세요.')
    if args.base_items:
        if any([args.mace_bases,args.liquid_recipes,args.augments,args.character,args.character_neighbors,args.korean_passives,args.passive_snapshot,args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain,args.character_class,args.character_ascendancy,args.character_scope,args.character_flag]) or args.character_kind!='all' or args.character_search!='identity' or args.character_extra_limit!=3 or args.limit<1:
            ap.error('--base-items는 다른 분야·필터·baseline과 분리하며 양수 --limit이 필요합니다.')
        from base_items import query as augment_query
        result=augment_query(args.query,args.limit,args.json,args.base_category,args.base_snapshot or '20260919')
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if args.mace_bases:
        if any([args.liquid_recipes,args.augments,args.character,args.character_neighbors,args.korean_passives,args.passive_snapshot,args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain,args.character_class,args.character_ascendancy,args.character_scope,args.character_flag]) or args.character_kind!='all' or args.character_search!='identity' or args.character_extra_limit!=3 or args.limit<1:
            ap.error('--mace-bases는 다른 분야·필터·baseline과 분리하며 양수 --limit이 필요합니다.')
        from mace_bases import query as augment_query
        result=augment_query(args.query,args.limit,args.json)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if args.liquid_recipes:
        if any([args.augments,args.character,args.character_neighbors,args.korean_passives,args.passive_snapshot,args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain,args.character_class,args.character_ascendancy,args.character_scope,args.character_flag]) or args.character_kind!='all' or args.character_search!='identity' or args.character_extra_limit!=3 or args.limit<1:
            ap.error('--liquid-recipes는 다른 분야·필터·baseline과 분리하며 양수 --limit이 필요합니다.')
        from liquid_recipes import query as augment_query
        result=augment_query(args.query,args.limit,args.json)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if args.augments:
        if any([args.character,args.character_neighbors,args.korean_passives,args.passive_snapshot,args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain,args.character_class,args.character_ascendancy,args.character_scope,args.character_flag]) or args.character_kind!='all' or args.character_search!='identity' or args.character_extra_limit!=3 or args.limit<1:
            ap.error('--augments는 다른 분야·필터·baseline과 분리하며 양수 --limit이 필요합니다.')
        from augment_reference import query as augment_query
        result=augment_query(args.query,args.limit,args.json)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if args.passive_snapshot and not (args.korean_passives or (args.character and args.character_neighbors)):ap.error('--passive-snapshot은 --korean-passives 또는 --character --character-neighbors와 함께 사용하세요.')
    if args.character_neighbors and not args.character:ap.error('--character-neighbors는 --character와 함께 사용하세요.')
    if args.korean_passives:
        if any([args.character,args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain,args.character_class,args.character_ascendancy,args.character_scope,args.character_flag]) or args.character_kind!='all' or args.character_search!='identity' or args.character_extra_limit!=3 or args.limit<1:
            ap.error('--korean-passives는 다른 분야·필터와 분리하며 양수 --limit이 필요합니다.')
        from korean_passive_reference import search, markdown
        try: data=search(args.query,args.passive_snapshot or '20260918',args.limit)
        except (ValueError,FileNotFoundError) as exc:ap.error(str(exc))
        result=json.dumps(data,ensure_ascii=False,indent=2) if args.json else markdown(data)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            import sys
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if not args.character and (args.character_kind!='all' or args.character_class or args.character_ascendancy or args.character_extra_limit!=3 or args.character_search!='identity' or args.character_scope is not None or args.character_flag):ap.error('Character 전용 옵션은 --character와 함께 사용하세요.')
    if args.character:
        if any([args.mods,args.modifiers,args.gems,args.uniques,args.details,direction,args.baseline,args.dataset,args.korean_pages,args.page,args.category,args.base_id,args.item_class,args.generation_type,args.domain]) or args.limit<1 or args.character_extra_limit<0:
            ap.error('--character는 다른 분야/--baseline과 분리하며 --limit은 양수, --character-extra-limit은 0 이상이어야 합니다.')
        import sys
        if args.character_neighbors:
            if args.character_kind not in ('all','passives') or args.character_search!='identity' or args.character_class or args.character_ascendancy or args.character_scope or args.character_flag or args.character_extra_limit!=3:
                ap.error('1단계 조회는 정확한 nodes pointer를 지정하며 이름/효과 검색 필터·추가 상세 표시 옵션과 조합하지 않습니다.')
            from character_neighbors import query as neighbors_query
            try: result=neighbors_query(args.query,args.limit,args.json,args.passive_snapshot or '20260918')
            except (ValueError,FileNotFoundError) as exc:ap.error(str(exc))
        else:
            from character_lookup import query as character_query
            result=character_query(args.query,args.character_kind,args.character_class,args.character_ascendancy,args.limit,args.character_extra_limit,args.json,args.character_search,args.character_scope,args.character_flag)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return
    if direction and not args.gems: ap.error('지원 목록 조회는 --gems와 함께 사용하세요.')
    if not args.modifiers and any([args.base_id,args.item_class,args.generation_type,args.domain]):ap.error('base/class/generation/domain 옵션은 --modifiers와 함께 사용하세요.')
    if args.modifiers:
        if args.mods or args.gems or args.uniques or args.details or direction or args.dataset or args.limit<1:ap.error('--modifiers는 다른 분야 옵션과 함께 쓸 수 없으며 양수 --limit이 필요합니다.')
        import sys
        if args.korean_pages:
            from modifier_pages_lookup import query as korean_query
            result=korean_query(args.query,page=args.page,category=args.category,limit=args.limit,json_output=args.json)
        else:
            from modifier_reference import query as modifier_query
            result=modifier_query(args.query,base_id=args.base_id,item_class=args.item_class,generation=args.generation_type,domain=args.domain,limit=args.limit,baseline=args.baseline,json_output=args.json)
        if args.output:args.output.write_text(result,encoding='utf-8')
        else:
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return

    if args.uniques:
        if args.gems or args.mods or direction or args.limit<1:
            ap.error('--uniques는 양수 표시 제한이 필요하며 --gems/--mods/젬 관계 옵션과 함께 사용할 수 없습니다.')
        from unique_reference import query as unique_query
        import sys
        result=unique_query(args.query,args.dataset,args.limit,args.json,args.baseline,args.details)
        if args.output: args.output.write_text(result,encoding='utf-8')
        else:
            if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return

    if args.gems:
        from gem_reference import query
        import sys
        if args.mods or args.limit < 1:
            ap.error('--gems는 양수 표시 제한이 필요하며 --mods와 함께 사용할 수 없습니다.')
        result = query(args.query, args.dataset, args.limit, args.json, args.baseline,
                       direction,args.relation_limit,args.skill_id,args.support)
        if args.output:
            args.output.write_text(result, encoding='utf-8')
        else:
            if hasattr(sys.stdout, 'reconfigure'):
                sys.stdout.reconfigure(errors='backslashreplace')
            print(result)
        return

    if not DB.exists():
        raise SystemExit("DB not found. Run scripts/sync_and_build.py first.")
    con = sqlite3.connect(DB)
    q = f"%{args.query}%"

    if args.mods:
        rows = con.execute("""
        SELECT mod_id, name, generation_type, domain, required_level, raw_json
        FROM modifiers
        WHERE mod_id LIKE ? OR COALESCE(name,'') LIKE ? OR raw_json LIKE ?
        LIMIT ?
        """, (q,q,q,args.limit)).fetchall()
        for r in rows:
            print(f"\n[{r[2]} / {r[3]}] {r[1] or r[0]}  req={r[4]}")
            print(short(r[5]))
        print(f"\n{len(rows)} modifier result(s)")
        return

    sql = """
    SELECT dataset, entity_id, name, category, tier, attribute, tags_json, description, source_layer
    FROM entities
    WHERE (COALESCE(name,'') LIKE ? OR COALESCE(description,'') LIKE ? OR COALESCE(tags_json,'') LIKE ?)
    """
    params = [q,q,q]
    if args.dataset:
        sql += " AND dataset=?"
        params.append(args.dataset)
    sql += " ORDER BY dataset, lower(COALESCE(name,'')) LIMIT ?"
    params.append(args.limit)
    rows = con.execute(sql, params).fetchall()

    for ds, eid, name, cat, tier, attr, tags, desc, src in rows:
        print(f"\n[{ds}] {name}  ({cat or '-'}; tier={tier}; attr={attr}; source={src})")
        print("tags:", short(tags, 200))
        if desc:
            print(short(desc))
    print(f"\n{len(rows)} result(s)")

if __name__ == "__main__":
    import sys
    cli = sys.argv[1:]
    if "--historical" in cli:
        sys.argv.remove("--historical")
        main()
    else:
        if "--patch" in cli:
            cli.remove("--patch")
        from release_lookup import main as release_main
        release_main(cli)

