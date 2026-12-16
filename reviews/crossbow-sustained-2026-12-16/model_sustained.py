"""석궁 원거리 지속 딜 상대 모델 (추정). 이동불가 창에 기대지 않는 단일 보스 지속 딜.
단위 W/초 = 무기 기본 명중 1회 대비. 실제 DPS 아님. 배율·속도는 PoB ea2dafd L20.
attackSpeedMultiplier x 는 (1+x/100)배로 해석(Siege -25 = 25% 감소와 같은 규칙)."""
APS = 2.0                 # 무기 1.55 + 트리·장비 약 30%
RELOAD = 0.75             # 재장전 어림(트리 Rapid Reload 등 반영)
S_ELE = 1.24*1.25*1.2*1.06   # Heft, Elemental Focus, Deliberation, Execute III
S_PHYS = 1.3*1.24*1.2*1.06   # Pure Brutality, Heft, Deliberation, Execute III
ATTR = 1.30               # Attrition 60초 평균(피나클 장기전 1.45)

def plasma(added_scaled=False, expl_frac=0.5, n=1):
    added = 2.0/(APS/1.55) if added_scaled else 2.0
    shot = 1/APS + added
    dmg = n*(33.89 + 12.25*expl_frac)*S_ELE
    filler_t = RELOAD                      # 재장전 동안 Galvanic 연사(뒤 재장전, E823)
    filler = galv_rate()*filler_t
    return (dmg+filler)/(shot+filler_t)
def galv_rate(n=1):
    t = 1/(APS*4.0)                        # attackSpeedMultiplier 300
    clip, rl = 19, RELOAD/0.8              # 재장전 20% 감소(final)
    per = 1.09*S_ELE*n
    return per*clip/(clip*t*(1+0.1*(n-1)) + rl)
def rapid(n=1):
    t = 1/(APS*5.5)                        # 450
    per = 0.94*S_ELE*n                     # 화염. 점화 미반영
    return per/(t*(1+0.1*(n-1)))           # 탄창 100발, 재장전 무시
def storm_galv(hit_frac=0.4):
    # 태풍 파열 탄창 5회 x 3발 = 15발, 폭발 3.47(갈바닉 광선으로 기폭, 기폭 스킬 30%는 미적용)
    t_load = 5*(1/APS) + RELOAD
    expl = 15*hit_frac*3.47*S_ELE + 15*0.72*S_ELE*hit_frac
    t_det = 1.0                             # 기폭용 갈바닉 사격 시간(그 동안 갈바닉 피해도 들어감)
    return (expl + galv_rate()*t_det)/(t_load+t_det)

RES = {'맵 보스(저항 30%)':0.30, '피나클(저항 50%)':0.50}
def ele(res, pen=0.0, expo=0.0, ignore=False):
    if ignore: return 1.0
    return 1-max(res-expo,0)*(1) + 0 if False else 1-max(res-expo-pen,0)

engines = [
 ('플라스마 1발(추가 시간 고정)', plasma(), 'L'),
 ('플라스마 1발(추가 시간이 공속에 줄어듦)', plasma(True), 'L'),
 ('Galvanic 연사', galv_rate(), 'L'),
 ('신속한 사격(점화 제외)', rapid(), 'F'),
 ('태풍 파열+Galvanic 기폭(40% 명중)', storm_galv(0.4), 'L'),
 ('태풍 파열+Galvanic 기폭(20% 명중)', storm_galv(0.2), 'L'),
]
asc = [
 ('전직 없음',            dict(m=1.0)),
 ('인보커(치명 시 저항 무시+15% 추가, 치명 25% 가정)', dict(m=1.15, crit=0.25, ignore_on_crit=True)),
 ('샤먼(노출 -30·10% 추가)', dict(m=1.10, expo=0.30)),
 ('위치헌터(No Mercy 평균 30%)', dict(m=1.30)),
 ('젬링(Integrated Efficiency 어림 ×1.3)', dict(m=1.30)),
]
SHOCK = 1.30   # 감전 받는 피해 30%(플라스마 감전 효과 50%), 번개만
def run():
    for rn, res in RES.items():
        print('\n==', rn, '(Attrition×1.3, 번개는 감전×1.3, 화염은 감전 없음)')
        print('%-40s'%'엔진'+''.join('%14s'%a[0][:6] for a in asc))
        for en, base, el in engines:
            row=[]
            for an, a in asc:
                crit=a.get('crit',0)
                if a.get('ignore_on_crit'):
                    eff = crit*1.0 + (1-crit)*(1-res)
                else:
                    eff = 1-max(res-a.get('expo',0),0)
                sh = SHOCK if el=='L' else 1.0
                row.append(base*a['m']*eff*sh*ATTR)
            print('%-40s'%en+''.join('%14.1f'%v for v in row))
run()
print('\n참고: HVR(보류) 전직 없음 43~47 W/초(model.py, 물리라 저항 없음)')
