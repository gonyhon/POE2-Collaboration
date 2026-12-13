"""Boss-fight comparison model for Shadow trap engines (relative numbers only).

Rules taken from PoB-PoE2 dev 1.0 data/code (Data/Misc.lua, CalcOffence.lua, CalcTriggers.lua):
- Freeze buildup per hit = 2.1 * damage / PoiseThreshold * (1+inc) * more   (FreezeDamageScale 2.1)
- Each Freeze adds +500% to the freeze threshold for 14 s, stacking          (FreezeThresholdModifier/Duration)
- Boss PoiseThreshold = table * 6 (unique) * 3.13 (map boss) or * 9.38 (Xesht-class pinnacle)
- Ignite chance = 20 * fire hit / AilmentThreshold * more, flammability from hits in last 8 s adds up
- Ignite deals 20%/s of the hit for 5 s; only the strongest Ignite deals damage (max stacks 1)
- Exposure 50% less effect on uniques (not modelled: exposure left out of all variants)
Skill numbers are gem level 20 (PoB data): Shrapnel 127%, Freezing 181% + 8 x 31% (300% more freeze),
Concussive Icy Blast 1217% (consumes Freeze), Fire Trap 398% (ignite chance x4, ignite effect x2.5, Detonator),
Poison Trap gas explosion 634% fire when hit by a Detonator.
Everything else (weapon damage, increases, cooldown recovery, rearm) is an assumption and is swept or fixed below.
"""
import random, math, sys

def run(variant, rho, boss='map', seconds=120, seed=1, fb_inc=2.8, cdr=0.6, rearm_extra=0.5,
        consumes=4, cold_bonus=1.3, res_map=0.30, res_pin=0.50, verbose=False, aps=1.95, weaver=False, busy_frac=0.0, fire_bonus=1.0, fire_pen=0.0):
    rnd = random.Random(seed)
    A = 1.0                                  # ailment threshold (unit)
    P = A * (63 if boss == 'map' else 189)   # poise threshold relative to ailment threshold
    res = res_map if boss == 'map' else res_pin
    W = rho * A                              # damage of a 100% hit before element-specific scaling
    dt = 0.05
    # trap definitions: cooldown, uses
    traps = {'shrap': (3, 4), 'freeze': (6, 2), 'conc': (6, 3)}
    if variant.get('nofreeze'):
        del traps['freeze']
    if variant.get('fire'):
        traps.update({'poison': (3, 3), 'firet': (6, 2)})
    uses = {k: v[1] for k, v in traps.items()}
    cdq = {k: [] for k in traps}             # recharge timers (sequential recharge)
    pending = []                             # (time, trap) rearm triggers
    pen = 0.0; frozen_until = -1; cons_left = 0; penalties = []
    clouds = 0
    ignite_end = -1; ignite_dps = 0.0; flam = []   # (expiry, magnitude)
    dmg = {'icy': 0, 'cold': 0, 'phys': 0, 'fire': 0, 'ignite': 0, 'chaos': 0}
    freezes = 0
    t = 0.0
    more_conc = variant.get('more_conc', 1.0)
    tul = variant.get('tul', False)
    def hit_cold(coef, is_icy=False):
        nonlocal pen
        d = coef * W * cold_bonus            # cold: Heavy Frost / pen -> effectively 0 res on boss
        return d
    def fire_hit(coef):
        fr = res if t > frozen_until else 0.0   # Heavy Frost: ignore res of frozen enemies (hits only)
        fr = max(fr - fire_pen, 0.0)            # penetration cannot go below 0
        return coef * W * (1 - fr) * fire_bonus
    def add_freeze(colddmg, more):
        nonlocal pen, frozen_until, cons_left, freezes
        if t <= frozen_until:
            return
        active = sum(1 for e in penalties if e > t)
        pen += 2.1 * colddmg / P * (1 + fb_inc) * more * 100 / (1 + 5 * active)
        if pen >= 100:
            pen = 0; freezes += 1
            frozen_until = t + 4.0; cons_left = consumes
            penalties.append(t + 14)
    def apply_fire(fd, ignite_more=1.0, chance_more=1.0):
        nonlocal ignite_end, ignite_dps
        mag = 20 * fd / A * chance_more
        flam.append((t + 8, mag))
        total = sum(m for e, m in flam if e > t)
        if rnd.random() * 100 < total:
            dps = 0.2 * fd / (1 - (res if t > frozen_until else 0.0) + 1e-9) * ignite_more * 1.3  # unmitigated base, Ignite III faster
            dps_eff = dps * (1 - res)        # DoT takes full resistance
            if t > ignite_end or dps_eff >= ignite_dps:
                ignite_dps = dps_eff; ignite_end = t + 5 / 1.3
    def trigger(k):
        nonlocal cons_left, frozen_until, clouds
        if k == 'shrap' and variant.get('nofreeze'):
            dmg['phys'] += 1.27 * W * 1.6
            return
        if k == 'shrap':
            dmg['phys'] += 1.27 * W * (1 - 0.0) * 1.6      # include impale/fragment follow-up roughly
            # fragments (Ice Fragments on extraction) add cold + freeze buildup
            add_freeze(0.6 * W * cold_bonus, 1.0)
            dmg['cold'] += 0.6 * W * cold_bonus
        elif k == 'freeze':
            c = (1.81 + 8 * 0.31) * W * cold_bonus
            dmg['cold'] += c
            add_freeze(c, 4 * 1.5 * (1.4 if tul and variant.get('tul_on') == 'freeze' else 1.0))
        elif k == 'conc':
            if t <= frozen_until and cons_left > 0:
                d = 12.17 * W * cold_bonus * more_conc
                if tul and variant.get('tul_on') == 'conc':
                    dmg['chaos'] += 12.17 * W * 0.4 * more_conc * (1.0)   # gained chaos, scaled by same mods, chaos res 0
                dmg['icy'] += d
                cons_left -= 1
                if cons_left == 0:
                    frozen_until = t
            else:
                dmg['phys'] += 2.54 * W * 0.5   # shockwave (physical, never freezes)
                if variant.get('nofreeze') and t <= ignite_end:
                    dmg['fire'] += fire_hit(2.90)   # Embers vs ignited
        elif k == 'poison':
            clouds += 1
        elif k == 'firet':
            fd = fire_hit(3.98)
            dmg['fire'] += fd
            apply_fire(3.98 * W * fire_bonus, ignite_more=2.5 * variant.get('ign_more', 1.0), chance_more=4.0)
            if clouds:
                for _ in range(clouds):
                    ed = fire_hit(6.34)
                    dmg['fire'] += ed
                    apply_fire(6.34 * W)
                clouds = 0
    steps = int(seconds / dt)
    order = ['shrap', 'freeze', 'poison', 'firet', 'conc']
    busy_until = 0.0; throws = 0
    for s in range(steps):
        t = s * dt
        # dodge/move time: a fraction of each second unavailable for throwing
        if busy_frac and (t % 1.0) < busy_frac:
            continue_throw = False
        else:
            continue_throw = True
        # recharge
        for k, (cd, mx) in traps.items():
            q = cdq[k]
            if q and q[0] <= t:
                q.pop(0); uses[k] += 1
                if q:
                    pass
        # rearm triggers
        due = [p for p in pending if p[0] <= t]
        pending = [p for p in pending if p[0] > t]
        for _, k in due:
            trigger(k)
        # throw policy: Concussive only on frozen target; others on cooldown
        group_started = False
        for k in order:
            if k not in traps or uses[k] <= 0:
                continue
            if k == 'conc' and not variant.get('nofreeze') and not (t <= frozen_until and cons_left > 0):
                continue
            if k == 'conc' and variant.get('nofreeze') and not (t <= ignite_end):
                continue
            if not continue_throw:
                break
            if t < busy_until and not (weaver and group_started and k != 'conc'):
                continue
            if weaver and k != 'conc':
                if not group_started:
                    busy_until = t + 1 / (aps * 0.7); group_started = True; throws += 1
            else:
                busy_until = t + 1 / aps; throws += 1
            uses[k] -= 1
            cd = traps[k][0] / (1 + cdr)
            start = cdq[k][-1] if cdq[k] else t
            cdq[k].append(max(start, t) + cd)
            trigger(k)
            pending.append((t + 4.0, k))                 # 100% rearm after 4 s (Lead/Heavy Trap base)
            if rnd.random() < rearm_extra:
                pending.append((t + 8.0, k))
        # ignite ticks
        if t <= ignite_end:
            dmg['ignite'] += ignite_dps * dt
        flam = [f for f in flam if f[0] > t]
    total = sum(dmg.values())
    return total / seconds / W, freezes, {k: round(v / seconds / W, 2) for k, v in dmg.items()}

VARIANTS = {
    'A current': {},
    'B +Tul on Concussive (repl. Excision)': {'tul': True, 'tul_on': 'conc'},
    'C +fire layer (Poison+Fire Trap)': {'fire': True, 'more_conc': 1.16},   # Uhtred's Constellation +2 skills x 8%
    'D +charges (Combat Frenzy + Charge Inhibitor)': {'more_conc': 1.15},
    'E fire layer + Tul': {'fire': True, 'more_conc': 1.16, 'tul': True, 'tul_on': 'conc'},
}

if __name__ == '__main__':
    for boss in ('map', 'pin'):
        print('=== boss', boss)
        for rho in (0.1, 0.3, 1.0, 3.0):
            row = []
            base = None
            for name, v in VARIANTS.items():
                vals = [run(v, rho, boss, seed=s) for s in range(1, 6)]
                dps = sum(x[0] for x in vals) / len(vals)
                fr = sum(x[1] for x in vals) / len(vals)
                if base is None: base = dps
                row.append(f"{name.split()[0]} {dps/base:5.2f}x (fz {fr:4.1f})")
            print(f"rho={rho:4}: " + ' | '.join(row))
        # breakdown sample
        print(' breakdown A rho=1:', run(VARIANTS['A current'], 1.0, boss)[2])
        print(' breakdown C rho=1:', run(VARIANTS['C +fire layer (Poison+Fire Trap)'], 1.0, boss)[2])
