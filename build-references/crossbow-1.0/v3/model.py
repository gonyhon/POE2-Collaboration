"""석궁 v3 보스 피해 비교 모델 (2026-12-16)
단위 W = 무기 기본 명중 피해 배수. 20레벨 젬, 석궁 공격 속도 1.55, 치명 없음, 트리 일반 증가는 공통이라 제외.
DPUS = 스킬을 쓰는 1초당 피해(행동 시간 기준). 1.0 백그라운드 재장전 → 다른 탄약과 번갈아 쓰면 재장전 시간이 숨는다고 가정.
U = 보스가 고정(빙결·속박·감전사)된 시간 비율. 각 고정은 별도 한계치(+500%, 13~15초)라 엇갈려 걸 수 있다고 가정(PoB 상수, 게임 미확인).
모든 수치는 추정. 조건·출처는 문서 표에 적는다.
"""
APS=1.55
def t_shot(asm=0): return 1/(APS*(1+asm/100))

# ---- 엔진 정의 ----
# free/imm: 보스가 풀림/고정 상태의 DPUS(보조 전), S: 보조 5개 배율(보수,낙관), phys: 물리 비중
# safe_free: 풀린 보스 앞에서 이 스킬을 쓸 수 있는 비율(2초 충전 같은 스킬은 낮음). 못 쓰는 시간은 filler로 채움.
FILLER=6.8*2.6   # 갈바닉/신속 사격 수준 보조 적용 DPUS(=약 17.7)
E={
 'siege': dict(name='공성 연쇄(Siege Cascade)', free=6.88/t_shot(-25), imm=2.4*6.88/t_shot(-25), S=(3.3,3.85), safe_free=1.0,
               note='물리. 고정된 적 100% 증폭 + 품질 20%에 40% 추가(poe2db 툴팁 기재). 투사체 수 증가 미적용'),
 'plasma':dict(name='플라스마 폭발', free=33.89/(1/APS+2), imm=33.89/(1/APS+2), S=(3.0,3.27), safe_free=0.15,
               note='번개 80%. 2초 넘게 서서 충전 → 풀린 보스 앞에서는 거의 못 씀(F291)'),
 'rapid': dict(name='신속한 사격', free=0.94/t_shot(450), imm=0.94/t_shot(450), S=(3.0,3.6), safe_free=1.0,
               note='물리→열. 이동 중 연사. Rapid/Fresh Clip 배율 가정'),
 'frag':  dict(name='파편 탄환+빙결 소모', free=7.2/t_shot(0), imm=7.2/t_shot(0)+0.5*14.29*3/5, S=(2.9,3.3), safe_free=0.8,
               note='근접해야 10발 다 맞음. 빙결 1회당 유니크 3회 소모 가정(볼트당 소모 여부 CQ80)'),
 'hvr':   dict(name='고속 탄환+철갑 탄환(Riven)', free=0.7*(0.91/t_shot(325))+0.3*(5.8/t_shot(0)), imm=0.7*(0.91/t_shot(325))+0.3*(5.8/t_shot(0)), S=(2.6,3.2), safe_free=1.0,
               note='물리. 철갑으로 방어구 파괴→고속으로 소모. Riven 가산은 미포함(CQ95)'),
 'galvstorm':dict(name='갈바닉+태풍 파열 기폭', free=0.6*(1.09/t_shot(300))+0.4*((3*0.72+3*3.47*0.5)/t_shot(0)), imm=0.6*(1.09/t_shot(300))+0.4*((3*0.72+3*3.47*0.8)/t_shot(0)), S=(2.8,3.4), safe_free=1.0,
               note='태풍 파열 폭발 3.47(게임 데이터). 패치노트 6.32면 상향. 보스 근처 박힘 비율 50~80% 가정'),
}
# ---- 전직 ----
# dmg: 엔진별 (보수,낙관) 배율, U: 고정 비율 (보수,낙관), cost: 고정 유지에 드는 행동 시간 비율
ASC={
 '택티션':   dict(start='용병', U=(0.45,0.7), cost=0.15, dmg={'*':(1.0,1.05)}, note='속박된 적 행동 불가, 고정 누적 40% 증폭, 토템 +1'),
 '데드아이': dict(start='레인저', U=(0.25,0.4), cost=0.10, dmg={'siege':(1.1,1.2),'plasma':(1.5,2.2),'rapid':(1.5,2.2),'frag':(1.15,1.3),'hvr':(1.5,2.0),'galvstorm':(1.4,2.0)}, note='투사체 +1(공성 연쇄 미적용), 근접 20%'),
 '위치헌터': dict(start='용병', U=(0.25,0.4), cost=0.10, dmg={'*':(1.3,1.45)}, note='No Mercy 최대 40%, 컬링 5%'),
 '젬링':     dict(start='용병', U=(0.25,0.4), cost=0.10, dmg={'*':(1.18,1.3),'rapid':(1.3,1.45)}, note='+2레벨, 품질 효과'),
 '마스터 앳 암즈': dict(start='듀얼리스트', U=(0.35,0.55), cost=0.12, dmg={'plasma':(1.2,1.35),'galvstorm':(1.2,1.35),'frag':(1.2,1.33),'*':(1.0,1.1)}, note='번개→감전사(Storm Lord), 빙결 소모 +1'),
 '아마존':   dict(start='레인저', U=(0.25,0.4), cost=0.10, dmg={'*':(1.0,1.56)}, note='약점 노출 시 25% 증폭+기술 속도 40%(조건 미확인)'),
}
# 방어 배율(맵 보스 저항 30 / 피나클 50, 피나클 방어구 5081, 방어구 감소 = A/(A+10×피해)):
# (맵 보수, 맵 낙관, 피나클 보수, 피나클 낙관). 원소 낙관 = 노출 −30 확보, 보수 = 노출 없음.
DEF={'siege':(0.97,0.99,0.95,0.97),'plasma':(0.7,1.0,0.5,0.8),'rapid':(0.8,0.95,0.7,0.9),
     'frag':(0.75,0.9,0.65,0.85),'hvr':(0.95,1.0,0.9,1.0),'galvstorm':(0.7,1.0,0.5,0.8)}
def run(stage='pin'):
    rows=[]
    for ek,e in E.items():
        for ak,a in ASC.items():
            d=a['dmg'].get(ek,a['dmg'].get('*',(1,1)))
            out=[]
            for i in (0,1):
                U=a['U'][i]; S=e['S'][i]
                use_free=e['safe_free']; 
                free_part=(1-U)*(use_free*e['free']+(1-use_free)*FILLER/S)
                df=DEF[ek][(2 if stage=='pin' else 0)+i]
                dps=(U*e['imm']+free_part)*(1-a['cost'])*S*d[i]*df
                out.append(dps)
            rows.append((ek,ak,out[0],out[1]))
    return rows
if __name__=='__main__':
    for k,e in E.items(): print(f"{e['name']:22s} DPUS 풀림 {e['free']:5.1f} 고정 {e['imm']:5.1f} | {e['note']}")
    print()
    import sys
    for stage in ('map','pin'):
        print('###',stage)
        rows=sorted(run(stage),key=lambda r:-(r[2]*r[3])**0.5)
        for ek,ak,lo,hi in rows[:16]: print(f"{E[ek]['name']:22s} {ak:10s} {lo:5.0f} ~ {hi:5.0f}")
