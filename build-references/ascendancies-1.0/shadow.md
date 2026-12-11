# 쉐도우 전직 원문 (1.0)

출처와 대조 범위는 [README.md](README.md)를 보세요. 아래 본문은 영문 원문 그대로이고, `출처:` 줄만 덧붙였습니다. 이탤릭은 노드의 설명문(flavour text)입니다.

---

# Assassin

공식 공개: 2026-12-08. 문구 출처: https://vaal.tools/release-1-0/assassin/ (공식 이미지 Assassin_Tree_Part1·2.png. 전 항목 "Path of Exile official reveal" 표기)

노드 목록: Soul Collector, Reaper's Touch, Prospero's Blade, Dark Fortune, Lethal Venom, First Blood, Marked for Death, Veil of Night

### Soul Collector
Gain 1 Killstreak per Power of slain enemies

*The debt is not what drives you. A hunger for death fuels you now, feeding some dark urge within...*

#### Killstreak
Killstreak causes you to become stronger the more monsters you kill within an area, unlocking bonuses at the milestones below.

Milestone rewards are permanent within each area. If you go 8 seconds without killing an enemy, your Killstreak resets to the highest milestone you've achieved.

Milestones:
- 25: 15% More Evasion and Energy Shield
- 60: Gain 20 Reaper's Touch (once per area)
- 100: Gain 5 life on Opening Blow
- 150: Enemies in your Presence are Haunted
- 250: 8% increased Skill Speed
- 400: Intimidate enemies in your Presence on kill
- 600: Gain 5% increased Critical Hit chance per second up to 40%, resetting when you Critically Hit
- 800: 50% increased Opening Blow Threshold
- 1000: Culling Strike against Unique Enemies, with 100% increased Culling Strike Threshold

### Reaper's Touch
- Gain 1 Reaper's Touch per Power of slain Rare or Unique Enemies
- 15% more Damage against Unique enemies
- **(1.0.0 트리 데이터 12-11: "15% more Damage against Rare and Unique enemies"로 바뀜 — tree-export-diff.md)**

*A worthy mark holds sway over its lessers. Cut through that root, and watch the field wither as one.*

#### Reaper's Touch (설명)
You can have up to 100 Reaper's Touch.

You lose 1 Reaper's Touch if able when Hitting a Normal or Magic target to give that Hit Culling Strike and infinite Culling Strike threshold.

All Reaper's Touch is lost if you go 10 seconds without gaining any.

### Prospero's Blade
- Unlocks: Soul Contracts
- Unique Bosses drop Prospero's Coins when slain
- You can equip up to 2 Prospero's Coins

*As I lay at death's door, I reached for the coin. Prospero's deal bound my life to his will, for a price.*

(공식 이미지에 "Examples" 표시가 있으나 예시 문구는 전사되어 있지 않음 — 확인 불가)

### Lethal Venom
- Poisons you inflict deal Damage 30% faster
- Cannot inflict non-Necrotic Poison on targets already inflicted with non-Necrotic Poison
- Non-Necrotic Poison you inflict has 20% chance to be re-inflicted as Necrotic Poison after expiring, with an unscalable duration of 20 seconds
- **(1.0.0 트리 데이터 12-11: 50% chance, 16 seconds로 바뀜 — tree-export-diff.md)**

*The viper need only strike once.*

#### Necrotic Poison
Necrotic Poison behaves identically to regular Poison, except that Necrotic Poison does not count towards the maximum number of Poisons that can affect a target. This means that any number of Necrotic Poisons can affect a target at the same time, in addition to regular Poisons. Necrotic Poison also cannot be Spread.

A target can only be affected by a single Necrotic Poison from gas clouds at a time.

### Veil of Night
Grants Skill: Into The Shadows

Select one option to allocate
1. Veil of Night — Deflected Hits do not break Stealth
2. Elusive Shade — Deflect all Hits while in Stealth

*I will remain unseen under the veil of night.* (Veil of Night)
*I am but a shade, ephemeral and fleeting.* (Elusive Shade)

#### Into The Shadows
Spell — Trigger, AoE, Duration
Level: 18
Cooldown Time: 8.00s
Cast Time: Instant
Requires: Level 78

Your supernaturally enhanced reflexes allow you to turn the tables on enemies. This Skill is automatically Triggered when you are Hit, causing you to enter Stealth, create a Shade, and dull the senses of enemies around you, reducing their ability to detect you as if they were Blinded.

- Cannot be detected for 2 seconds after entering Stealth
- Shades have 1433 maximum Life
- Dulls the senses of enemies within 10 metre radius
- Enemy senses are dulled for 4 seconds

Additional Effects From Quality: 0(0-20)% increased Cooldown Recovery Rate

### First Blood
Grants Skill: Bloodstalker

*Prospero makes his choice. Their blood must be spilled. Who am I to deny his wish?*

#### Bloodstalker
Spell — Attack, Trigger, Projectile, AoE, Duration
Level: 18
Cost: 80 Mana
Cooldown Time: 9.00s
Cast Time: 0.60s
Requires: Level 78
Requires: Any Martial Weapon, Unarmed

Single out your prey and close in for the kill, entering Stealth and creating a Shade. A random nearby enemy is chosen as your Prey, and all other nearby enemies are Deathtouched, reducing their detection range. Killing your Prey heals you and Triggers a bloodsoaked dagger that Chains between Deathtouched enemies. This Skill can be used while using other Skills to interrupt them.

- Shades have 1433 maximum Life
- Deathtouch radius is 10 metres
- 10% increased Movement Speed while in Stealth
- Your Prey is singled out for 8 second duration
- Recover 15% of maximum Life when your Prey is slain
- Killing an enemy resets this Skill's Cooldown if it has no uses available and you are not in Stealth

Additional Effects From Quality: 0(0-20)% increased Cooldown Recovery Rate

### Marked for Death
Grants Skill: Assassin's Mark

*The mark is a brand upon your very soul. Once marked, there is no hope for escape.*

#### Assassin's Mark
Mark — Duration
Level: 18
Cost: 59 Mana
Cooldown Time: 1.00s
Use Time: 0.50s
Requires: Level 78

Mark a target, making them more susceptible to being Immobilised. Immobilising the target Activates the Mark, inflicting potent Critical Weakness and Consuming the Mark.

- Limit 1 Marked target
- Hits against Marked target cause 34% increased Immobilisation buildup
- Marked target is Frozen, Electrocuted, Stunned or Pinned when Hit while Primed for the corresponding Debuff
- Inflict 10 Critical Weakness with 42% increased Magnitude on the target when Activated
- Mark duration is 4 seconds

Additional Effects From Quality: Hits against Marked target cause +0(0-20)% increased Immobilisation buildup

### Dark Fortune
- Regenerate 3 Darkness per second
- Darkness Remnants you create also grant 5 Shadowcloak

*Prospero, lend me your power, and I will fill your Underworld with souls.*

#### Darkness
Ambushing Attacks expend all of your Darkness to deal 2% more damage per Darkness expended. By default you have 30 maximum Darkness, and Darkness only decays if you do not gain any for a long time.

Darkness and Rage fight for control of your emotions. Gaining Darkness while you have Rage will cause you to lose Rage if there isn't space for both, and vice versa.

#### Shadowcloak
Shadowcloak is a stacking Buff with infinite duration.

Each stack of Shadowcloak causes you to take -1 Pre-mitigation Physical Damage from Hits. You lose stacks equal to the amount of damage that was Mitigated.

---

# Infiltrator

공식 공개: 2026-12-08. 문구 출처: https://vaal.tools/release-1-0/infiltrator/ (공식 이미지 Infiltrator_Part1·2.png. 전 항목 "Path of Exile official reveal" 표기)

노드 목록: The Grand Heist, Perfect Crime, Leave No Trace, Stolen Sight, Target: Maligaro's Workshop, Target: The Lord's Labyrinth, Expert Planning, Target: Cadigan's Forge

### Expert Planning
- 30% increased Cooldown Recovery Rate
- Non-Instant Skills have +1 Cooldown Use
- **(1.0.0 트리 데이터 12-11: "Non-Instant Skills with Cooldowns have +1 Cooldown Use" — tree-export-diff.md)**

*A good thief improvises. A great thief never has to.*

### Stolen Sight
- Enemies Blinded by you have 30% reduced Critical Hit Chance
- You have Stolen Sight while a Blinded enemy is in your Presence

*They cannot catch what they cannot see.*

#### Stolen Sight (버프)
Vision is a valuable tool of the master thief. The Stolen Sight Buff grants:
- 20% more Accuracy Rating
- 20% more Evasion Rating
- 30% increased Critical Hit Chance

Modifiers to Magnitude of Blind you inflict also apply to Stolen Sight.

### Perfect Crime
- Grants Skill: Scapegoat
- 20% of Damage from Hits is taken from your nearest Shade's Life before you

*When the blame falls, leave them chasing shadows.*

#### Scapegoat
Buff — Persistent, Trigger, Duration
Level: 18
Cooldown Time: 3.00s
Requires: Level 78

When you're caught in a sticky situation, a decoy is the perfect tool to throw pursuers off the scent. While active, being Hit Triggers the creation of a Shade near you.

- Shades have 1433 maximum Life

Additional Effects From Quality: Shades have 0(0-20)% increased maximum Life

### The Grand Heist
Select one option to allocate
1. Grants Item: Maligaro's Perfection
2. Grants Skill: Izaro's Prototype
3. Grants Skill: Cadigan's Masterwork

*Put your life on the line for the ultimate prize.*

#### Maligaro's Perfection (아이템)
- Grants Skill: Level 1 Maligaro's Extraction
- Extract an additional Impale on Hit

*An arm grotesque, flesh filled with agony, yet the power it wields is worth the price.*

#### Maligaro's Extraction
Attack — Projectile, AoE, Physical, Channelling
Level: 1
Cost: 4.7 Mana per second
Attack Speed: 130% of base
Attack Damage: 10%
Requires: Any Martial Weapon

Channel Maligaro's Power, extend your arm and rip the Impales from targets in front of you, pulling the shards into your grasp. Releasing the Skill fires the shards.

Extraction
- Hits up to 4 targets per Attack time
- Removes Impales from Corpses instead if no target was Hit
- Cannot Impale
- Modifiers to Attack speed also affect this Skill's cost
- Extraction radius is 6 metres
- Can Extract up to 50 Impales per use

Additional Effects From Quality: Hits up to +0(0-2) targets per Attack time

#### Izaro's Prototype
Totem — AoE, Duration, Nova
Level: 18
Cost: 78 Mana
Requires: Level 78

Raise Izaro's Prototype Totem, which holds your Hazards in stasis, preventing them from being Triggered by enemies. It periodically releases a Pulse, detonating and Rearming the Hazards.

- Totem duration is 10 seconds
- Limit 1 Totem
- Totem has +55% to all Elemental Resistances
- Totem has +25% to Chaos Resistance
- Pulse radius is 4 metres
- Pulses every 2 seconds
- Modifiers to Cooldown Recovery Rate also apply to Pulse frequency

Additional Effects From Quality: +0(0-2) seconds to Totem duration

#### Cadigan's Masterwork
Buff — Persistent
Level: 18
Requires: Level 78

You are accompanied by a Masterwork Verisium Sentry that grants you random Runic Modifiers. The Modifiers granted change randomly between areas.

- 52% chance to grant one Runic Modifier
- 35% chance to grant two Runic Modifiers
- 13% chance to grant three Runic Modifiers

### Target: Maligaro's Workshop
You discovered Maligaro's Workshop and stole the Black Venom, granting:
- Impales inflicted are Spectral
- Chaos area damage dealt when Extracting Impales inflicts Neurotoxin

*Inquisitor Maligaro was among the most innovative thaumaturgists of the Eternal Empire. His black venom was known to cripple with even the smallest of doses.*

#### Neurotoxin
Certain effects allow Chaos damage from Hits to inflict Neurotoxin. Neurotoxin accumulates until it reaches 100%, then Immobilises the target for 5 seconds, preventing them from moving or acting. Players instead have their movement speed Slowed by 70% and cannot act for 3 seconds. In all cases, the target also takes 20% increased Chaos damage for the duration.

The base Magnitude of Neurotoxin is 1% for every 5% of the target's Ailment Threshold dealt as Chaos damage. Neurotoxin from multiple Hits stacks, but all accumulated Neurotoxin on a target is lost if they do not gain any for 8 seconds.

A target that accumulates 100% Neurotoxin while already Immobilised will maintain 100% Neurotoxin until they gain more while no longer Immobilised.

Targets are immune to Neurotoxin for 12 seconds after its effects end.

#### Spectral Impale
Spectral Impales behave identically to Impale, except that when Extracted they add Chaos damage instead of Physical damage, and cause an explosion that deals unscalable Chaos damage equal to 60% of the stored damage to the target and all other targets within 1.5 metres.

### Target: The Lord's Labyrinth
Grants Skill: Dart Traps

You secretly entered the Lord's Labyrinth, taking its defences for your own:
- Trigger Dart Traps when one of your Hazards detonate

*Izaro's imperial heart sought to build the ultimate trial. His trap-laden garden must hold many forgotten tools of great challenge.*

#### Dart Traps
Attack — Trigger, Projectile, Hazard
Level: 18
Cooldown Time: 0.40s (5 uses)
Attack Damage: 120%
Requires: Level 78

This skill is Triggered when your Hazards are activated, and fires Maiming and Poisoning darts in a cross pattern.

- Hits inflict Poison
- Maim on Hit
- Fires 4 Projectiles in a circle

Additional Effects From Quality: 0(0-20)% increased Effect of Maim

### Target: Cadigan's Forge
You infiltrated the forges of Kalguur, and returned with the secrets of Runeforging:
- +1 to maximum Runic Ward per 5 Armour and Evasion on Equipped Body Armour
- +2 to maximum Runic Ward per 5 Energy Shield on Equipped Body Armour
- Chosen Skill has 100% increased Runic Ward Cost Efficiency and no Reservation

Select one option to allocate
1. Grants Skill: Leylines
2. Grants Skill: Remnants of Kalguur
3. Grants Skill: Conductive Runes
4. Grants Skill: Fragments Of The Past

*The King of Kalguur's personal forge is tended by untold hammers. Legends of what they've wrought somehow have carried across the sea.*

#### 선택지 스킬 (전직 페이지 밖 문구 — 기존 스킬)
아래는 vaal.tools 개별 스킬 페이지 문구입니다. 전직 공개 이미지에는 본문이 없습니다.

**Leylines** (1.0 표기, https://vaal.tools/skills/leylines/) — Buff, AoE, Duration, Persistent / Reservation: 30 Spirit / Requires: Level (46–90)
While active, areas of intense runic energy are revealed to you. Standing over them grants you a powerful damage boost but constantly drains your Runic Ward. Running out of Runic Ward causes the energy to temporarily dissipate.
1.0 패치노트: Leylines: Now has 20% more Area of Effect (previously +1m to Radius). Leylines: Now grants Deal 10-29% more Damage while on a Leyline at gem levels 1-20 (previously just Spell Damage).

**Remnants of Kalguur** (1.0 표기, https://vaal.tools/skills/remnants_of_kalguur/) — Buff, Persistent, Remnant / Reservation: 30 Spirit / Requires: Level (22–90)
While active, enemies you Immobilise or kill have a chance to generate a Runic Ward Remnant. These Remnants can Overflow your Runic Ward.
1.0 패치노트: Remnants of Kalguur: Now has 50% chance to spawn a Remnant on Immobilising an Enemy (previously only when you Stunned an Enemy).

**Conductive Runes** (https://vaal.tools/skills/conductive_runes/, 판본 표기 없음) — Attack, Lightning, AoE, Duration, Hazard / Cost: (15–81) Ward / Requires: Level (41–90)
Spend Runic Ward to create a number of Hazardous Runes in a cone in front of you, which arm after a time. After arming, these Runes will activate when enemies step on them, exploding to deal Attack damage that is not based on your Weapon's damage and apply Electrocution buildup.
- Rune duration is 10 seconds / Runes arm after 0.4 seconds / Limit 20 active Runes / Runes detonate 0.3 seconds after activation / Creates 10 Runes / Runes emerge within a 8.5 metre length cone
- Explosion: Attack Damage (50–204)%, Converts 100% of Physical damage to Lightning damage, 50% more Electrocution buildup from Hits with this skill, Rune explosion radius is 1.4 metres

**Fragments Of The Past** (https://vaal.tools/skills/fragments_of_the_past/, 판본 표기 없음) — Attack, Cold, Projectile, AoE, Duration, Trigger, Sustained / Cost: (11–59) Ward / Requires: Level (14–90), Any Martial Weapon, Unarmed
Spend Runic Ward to create a Verisium volcano that deals damage on initial eruption and Triggers Ice Fragments.
- Limit 1 Volcano / Volcano duration is 8 seconds / Initial eruption Triggers Ice Fragments with 2 additional Projectiles / Triggers Ice Fragments every 0.5 seconds / Eruption radius is 1.2 metres
- Ice Fragments: Attack Damage (45–163)%, Detonation Time is 2.5 seconds, Converts 100% of Physical damage to Cold damage, Fires 2 Projectiles, Explosion radius is 1.8 metres

### Leave No Trace
- Non-Persistent Area Fire Skills are Detonators
- Skills detonated by Detonators deal 20% more Damage

*Let them search through the ashes. They'll find no answers there.*
