# 듀얼리스트 전직 원문 (1.0)

출처와 대조 범위는 [README.md](README.md)를 보세요. 아래 본문은 영문 원문 그대로이고, `출처:` 줄만 덧붙였습니다. 이탤릭은 노드의 설명문(flavour text)입니다.

---

# Knight

공식 공개: 2026-12-08. 문구 출처: https://vaal.tools/release-1-0/knight/

노드 목록(vaal.tools 표기 순서): Glory Generation, Glorious Entrance, Glory Generation (upper branch), Lead the Crusade, Banner Duration, Bannerlord, Armour and Evasion, Honourbound, Companion Damage, Empowered Attack Damage, Esteemed Mentor, Righteous Bastion, Oathsworn, Block

### Companion Damage
Companions deal 15% increased Damage

출처: ExileCon 2026 Day 1 방송 5:34:56 (공식 이미지 아님)

### Armour and Evasion
15% increased Armour and Evasion Rating

출처: ExileCon 2026 Day 1 방송 2:29:15 (공식 이미지 아님)

### Banner Duration
Banner Skills have 25% increased Duration

출처: ExileCon 2026 Day 1 방송 2:29:16 (공식 이미지 아님)

### Bannerlord
Select one option to allocate
1. Grants Skill: Maraketh Standard
2. Grants Skill: Karui Standard
3. Grants Skill: Vaal Standard
4. Grants Skill: Ezomyte Standard
5. Grants Skill: Kalguuran Standard

출처: 공식 공개 이미지

#### Maraketh Standard
Attack — Buff, Persistent, Trigger, AoE, Duration
Level: 15
Requires: Level 64

Your placed Banners periodically kick up Whirlwinds, Slowing enemies and Blinding them in its area of effect. Entering or leaving the Whirlwind collapses it, dealing damage, causing Knockback and Buffing nearby Allies.

- Create 3 Whirlwinds when you place a Banner
- Placed Banners create a Whirlwind every 2.2 seconds
- Placed Banners add a Stage to a Whirlwind in their area every second
- Modifiers to Cooldown Recovery Rate also apply to Whirlwind creation and Stage gain frequency

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

#### Karui Standard
Attack — Buff, Persistent, Trigger, Melee, Slam, AoE, Duration
Level: 15
Requires: Level 64

Your placed Banners periodically thrust Earthen protrusions from the ground. Warcries performed near these protrusions will cause them to shatter, Slamming surrounding enemies and Buffing nearby Allies.

- Create 3 Earthen Protrusions when you place a Banner
- Placed Banners create an Earthen Protrusion every 1.4 seconds
- Modifiers to Cooldown Recovery Rate also apply to Earthen Protrusion frequency

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

#### Vaal Standard
Spell — Buff, Persistent, Trigger, AoE, Physical, Duration
Level: 15
Requires: Level 64

Your placed Banners periodically forms fields of Blood Ground, dealing damage over time to enemies in its area of effect, and Buffing Allies that enter them for a short time.

- Create 2 Blood Fields when you place a Banner
- Placed Banners create a Blood Field every 8 seconds
- Modifiers to Cooldown Recovery Rate also apply to Blood Field frequency

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

#### Ezomyte Standard
Buff — Persistent, AoE, Aura, Meta
Level: 15
Requires: Level 64

Your placed Banners apply the socketed Curse Skill to any enemies within their area.

- Banner Auras also apply socketed Curse Skills to enemies
- Supported Curses have 20% less Magnitudes

Additional Effects From Quality: Supported Curses have 0(0-5)% more Magnitudes

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

#### Kalguuran Standard
Attack — Buff, Persistent, Trigger, AoE, Lightning, Duration, Hazard
Level: 15
Requires: Level 64

Your placed Banners periodically mark the ground with runes. These Runemarks explode when enemies approach dealing Attack damage that is not based on your Weapon's damage, applying Electrocution Buildup, and Buffing nearby Allies.

- Create 6 Runemarks when you place a Banner
- Placed Banners creates a Runemark every 0.75 seconds
- Modifiers to Cooldown Recovery Rate also apply to Runemark frequency

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

### Honourbound
Grants Skill: Honourbound Blade
- Gain 4 Valour every 2 seconds while a Rare or Unique monster is in your Presence
- Gain 4 Valour per 10 Glory consumed

출처: 공식 공개 이미지

#### Honourbound Blade
Attack — Trigger, Melee, AoE
Level: 15
Requires: Level 64

Generate Valour in combat to become Honourbound, causing your Strikes to consume Valour to launch forward Waves of Justice.

- Become Honourbound on reaching maximum Valour
- While Honourbound, Strikes consume 5 Valour to Trigger Waves of Justice
- Cannot gain Valour while Honourbound
- Count as having maximum Valour while Honourbound

Skills can be managed in the Skills Panel.

### Righteous Bastion
Gain Guard for 4 seconds equal to 25% of Damage Blocked

출처: 공식 공개 이미지

### Block
8% increased Block chance

출처: ExileCon 2026 Day 1 방송 5:35:01 (공식 이미지 아님)

### Glory Generation
Skills which require Glory generate 1 Glory every 2 seconds

출처: ExileCon 2026 Day 1 방송 2:30:16 (공식 이미지 아님)

### Glorious Entrance
Grants Skill: Liberator's Chariot

출처: 공식 공개 이미지

#### Liberator's Chariot
Banner — Attack, Melee, AoE, Physical, Duration, Channelling, Travel, Conditional
Level: 15
Cost: 7.2 Mana per second
Added Attack Time: +0.10s
Attack Damage: 558%
Requires: Level 64

Build Glory by Attacking enemies. When you have maximum Glory, you may Channel to ride into battle on the Liberator's Chariot, causing significant Stun buildup, pushing through enemies and exploding when crashing into obstacles that cannot be pushed. Provides a Banner Aura while Channelling which is placed when the charge ends.

Charge
- This skill generates 50% less Glory from Unique Monsters
- Requires 100 Glory to use
- This skill generates 100% of Monster Power as Glory when you Hit with an Attack
- 400% more Stun buildup
- Charge speed is affected by Movement Speed modifiers instead of Attack Speed modifiers
- 30% increased Movement Speed while Charging
- Standards are Triggered while Charging with 100% increased Cooldown Recovery Rate

Skills can be managed in the Skills Panel.

### Esteemed Mentor
Grants Skill: Summon Squire

출처: 공식 공개 이미지

#### Summon Squire
Minion — Companion, Persistent, Meta
Level: 15
Requires: Level 64

Summon a Reviving Companion to aid you in combat. Your Squire can be given equipment in the Skills Panel and will use socketed Skills.

- Squire is one level lower than you
- Squire has 90 to all Attributes
- Squire has +25 to each Attribute per Socketed Gem which requires that Attribute, doubled for single-Attribute Gems
- Can only use non-Talisman Melee Martial Weapons
- Can only use Melee Attacks, Warcries and Marks
- Cannot use Skills granted by equipment
- Squire deals 20% more Damage for each different Skill they have used in the past 8 seconds
- Squire takes 80% less Damage
- Increases and Reductions to Squire's maximum Life instead apply to Toughness
- Squire has +30% to all Elemental Resistances

Additional Effects From Quality: Squire has 0(0-20) to all Attributes

Place one or more Skill Gems into this Meta Gem's sockets in the Skills Panel. The socketed Skills will be incorporated into the Meta Gem's effect.

### Glory Generation (upper branch)
Skills which require Glory generate 1 Glory every 2 seconds

출처: r/PathOfExile2 게시물 (공식 이미지 아님)

### Lead the Crusade
Skills which require Glory generate 3 Glory every 2 seconds

Select one option to allocate
1. 15% more Damage while a single Rare or Unique enemy is in your Presence / 15% less Damage taken while Surrounded
2. 15% more Damage while Surrounded / 15% less Damage taken while a single Rare or Unique enemy is in your Presence

출처: 공식 공개 이미지 (Claude 표본 대조 일치)

### Empowered Attack Damage
Empowered Attacks deal 20% increased Damage

출처: r/PathOfExile2 게시물, notawheel 게임 화면 3:04. **중국어에서 번역한 문구, 영문 표현 미확정** (공식 이미지 아님)

### Oathsworn
When you become Honourbound, gain a random non-damaging Shrine buff for 20 seconds

출처: 공식 공개 이미지

---

# Master at Arms

공식 공개: 2026-12-10. 문구 출처: https://vaal.tools/release-1-0/master-at-arms/ (공식 이미지 5장과 전체 대조 일치)

노드 목록: Lessons in War(하위: Forge of the Molten One / Tempest of the Snowy Peaks / Conduit of the Stormy Seas 와 각 하위 노드 4개), Traditions of Combat, Formative Years, Defensive Styles, Manifold Master

### Lessons in War
Select a Skill learned from your time with a Warband
Enables a set of passives associated with the selected Skill

Select one option to allocate
1. Grants Skill: Forge of the Molten One
2. Grants Skill: Tempest of the Snowy Peaks
3. Grants Skill: Conduit of the Stormy Seas

#### Forge of the Molten One
Attack — Trigger, AoE, Fire, Duration
Level: 15
Cost: 66 Mana
Cooldown Time: 6.00s
Requires: Level 64
Requires: Any non-Talisman Melee Martial Weapon

Superheat your weapon and hurl it at the target location, encapsulating it in a molten sphere. Standing near the sphere periodically grants you Redblade-Forged, which is Consumed by your Strikes to unleash a fiery flare. Slams that hit the sphere cause an eruption of lava. Reusing this Skill recalls your weapon.

- Cannot Attack with thrown weapon until recalled
- Molten Sphere has 6 base durability
- Slams reduce Sphere durability by 1
- Gain Redblade-Forged every 0.6 seconds while within 3 metres of your Molten Sphere
- Redblade-Forged causes Strikes to Trigger a Flare
- Molten Sphere duration is 10 seconds

Additional Effects from Quality: Molten Sphere has +0(0-4) base durability

#### Tempest of the Snowy Peaks
Attack — Trigger, Melee, AoE, Cold, Duration
Level: 15
Cooldown Time: 6.00s
Requires: Level 64
Requires: Any non-Talisman Melee Martial Weapon

Coat your weapon in frost and hurl it at the target location, enveloping it in an icy Tempest. Projectiles that touch the Tempest are copied and Trigger a burst of ice at the end of their flight. Slamming the Tempest Triggers bursts of ice under nearby enemies. Reusing this Skill recalls your weapon.

- Cannot Attack with thrown weapon until recalled
- Tempest has 10 base durability
- Slams reduce Tempest durability by 2
- Projectiles reduce Tempest durability by 1
- Icy Slam targets enemies within radius of 4 metres
- Tempest duration is 10 seconds

Additional Effects from Quality: Copied Projectiles gain added Cold damage equal to 0(0-10)% of thrown weapon's damage

#### Conduit of the Stormy Seas
Attack — Trigger, Melee, Projectile, AoE, Lightning, Duration, Chaining
Level: 15
Cooldown Time: 6.00s
Requires: Level 64
Requires: Any non-Talisman Melee Martial Weapon

Charge your weapon and hurl it at the target location, creating an electrified Conduit. Striking the Conduit Triggers Living Conduits to emerge and fire lightning bolts at enemies. Projectiles that pass through the Conduit cause it to Trigger deadly Brinerot Arcs. Reusing this Skill recalls your weapon.

- Conduit can Trigger Brinerot Arc once every 0.15 seconds
- Conduit base Durability is 10
- Cannot Attack with thrown weapon until recalled

Additional Effects from Quality: Conduit base Durability is 0(0-4)

#### Conduit 하위 노드
- **Deadly Current:** Brinerot Arcs Chain an additional time / Create an additional Conduit — *The Brinerot can read the sea and sky, and answer both in kind.*
- **Lightning Strikes:** Strike Skills you use within the Conduit's radius also cause it to Trigger Brinerot Arc — *Move as thunder. You and the storm strike as one.*
- **The Storm Lord:** Lightning Damage from Hits does not contribute to Shock Chance / Lightning damage from Hits Contributes to Electrocution Buildup / Targets you Electrocute are Shocked — *Lightning can be harnessed and redirected in ways nature never intended.*
- **Tsoatha's Blessing:** Gain added Lightning Attack damage equal to 30% of thrown weapon's Lightning damage — *The sea is but a liaison to the unfathomable power lying in ruins below.*

#### Forge 하위 노드
- **Forged in Pain:** Molten Eruptions grant Redblade-Forged on Hit — *Feed the forge with what you seek to deliver - pain.*
- **Heat Mirage:** Consuming Redblade-Forged causes a Forged Mirage to Echo the Strike — *In the blistering heat, the air shimmers. Hallucination or no, the caldera strikes.*
- **From the Ashes:** Ignites you inflict spread to other Enemies that stay within 1.5 metres for 0.5 seconds — *Weakness is a disease to be cleansed by your fire.*
- **Molten Offering:** Gain added Fire Attack damage equal to 30% of thrown weapon's Fire damage — *The Redblade throw sacrifices into the caldera. The Molten One answers.*

#### Tempest 하위 노드
- **Myriad Flurry:** Create 3 Tempests with 40% less Durability / Tempests no longer copy Projectiles — *In a blizzard, your enemies cannot see the danger right in front of their face.*
- **Avalanche:** Tempests destroyed by Projectiles Trigger Icy Slam under enemies within their radius — *A well-placed arrow can set off a devastating chain reaction.*
- **One with Winter:** Freeze you inflict can be Consumed +1 times before being removed — *The Mutewind do not simply endure the cold. They use it to their advantage.*
- **Mountain's Favour:** Gain added Cold Attack damage equal to 30% of thrown weapon's Cold damage — *Those who survive thirty days upon the glacial peaks earn their name, and the mountain's favour.*

### Traditions of Combat
Choose a culture from which to learn and unlock passive benefits

Select one option to allocate
1. Vaal Artefacts
2. Maraketh Artefacts
3. Karui Artefacts

*After Oriath fell, you studied another culture's methods of violence and adapted them as your own.*

#### Vaal Artefacts
- 10% chance to Aggravate Bleeding on targets you Hit with Attacks
- Weapons have 30% reduced Attribute Requirements
- Life Leech recovers based on your Fire damage as well as Physical damage

*From the Vaal, you learned to utilise the suffering of others for your benefit.*

#### Maraketh Artefacts
- Cold Damage from Hits also Contributes to Flammability and Ignite Magnitudes
- Hits from your Sand Disks inflict 1 Wind Blade
- 15% increased Strength

*From the Maraketh, you learned how to manipulate the sands as if Garukhan herself guided your blade.*

#### Karui Artefacts
- +200 to maximum Life
- Attacks gain added Physical damage equal to 15% of their Life Cost
- Using a Mana Flask grants Guard equal to 100% of Flask's recovery amount for 4 seconds

*From the Karui, you learned to channel your pain and loss into a force by which to crush your enemies.*

### Defensive Styles
Select one option to allocate
1. Prevent 0.5% of Life Loss from Hits per Rage up to 50%, then lose that much Life over 4 seconds / 30% less effects of Rage
2. Life Leech can Overflow maximum Life / 80% less amount of Life Leeched while on Full Life
3. Deflect the next Hit you take if you haven't Deflected Recently / Deflecting grants a Frenzy Charge if you haven't Deflected Recently

*The first lesson of the arena? Stay alive. None can slay you if they cannot hit you.*

### Formative Years
Select a clever trick learned in your youth

Select one option to allocate
1. Grants Skill: Blades of the Blackguard
2. Grants Skill: Blood of the Arena
3. Grants Skill: Sand of the Dunes

#### Blades of the Blackguard
Attack — Trigger, Melee, Sustained, Duration
Level: 13
Cost: 0 Mana
Cooldown Time: 0.50s (5 uses)
Attack Damage: 66%
Requires: Level 52
Requires: Any Martial Weapon, Unarmed

Your Blackguard training showed you the power of shocking brutality. Your Slams Trigger Blades of the Blackguard to erupt at their target location, dealing damage to nearby targets. These blades can be charged with Chaining Lightning beams, causing them to fire their own periodic Chain Lightning.

- This Skill is Triggered when you use a Slam
- Triggers a Blade eruption per 2.5 square metres of Slam area, up to 5 Blades
- Eruption radius is 1 metre
- Blade duration is 8 seconds
- Blades charge for 4 seconds when Hit by Lightning beams
- Limit 10 active Blades

Additional Effects from Quality: +0(0-0.4) metres to eruption radius

#### Blood of the Arena
Buff — Persistent, Physical
Level: 15
Requires: Level 64

Your formative years were bathed in blood. Your Physical Hits cause Blood Loss, and Leech Life based on the target's Blood Loss.

- 20% of Physical damage dealt by your Hits causes Blood Loss
- 32% of Blood Loss on enemies Leeched as Life on Killing Blow
- 18% of Blood Loss Consumed is Leeched as Life

Additional Effects from Quality: 0(0-5)% of Physical damage dealt by your Hits causes Blood Loss

#### Sand of the Dunes
Attack — Trigger, AoE, Sustained, Duration
Level: 15
Attack Damage: 47%
Requires: Level 64

Barely scraping a living surrounded by the sands of a harsh desert has taught you many tricks. Trigger a Sand Disk when you Heavy Stun a target.

- Cannot Stun enemies
- Disks gain up to 150% more area of effect over their base duration
- Disks Hit every 0.15 seconds
- Disk duration is 1.4 seconds

Additional Effects from Quality: +0(0-0.4) seconds to Disk duration

### Manifold Master
- Gain an additional Weapon Set
- Select 1 free Weapon Mastery for each Weapon Set
- Weapons have 20% reduced Attribute Requirements
- 6 Passive Skill Points become Weapon Set Skill Points

*Even mundane objects are lethal in your hands. Master a weapon, and you're unstoppable.*

#### Weapon Mastery: Pinpoint
- 20% more Ignite duration
- 20% increased Cooldown Recovery Rate
- 20% less Movement Speed Penalty from using Skills while moving

*Expertise does not come from firing the weapon, but from what you do after you fire.*

#### Weapon Mastery: Ruin
- Strikes deal Splash Damage
- Generate 1 Glory when you kill an enemy
- Warcries Empower an additional Attack

*Many weapons require honing your finesse. This one requires brute strength.*

#### Weapon Mastery: Conviction
- 20% of Blood Loss on enemies Leeched as Life on Killing Blow
- Physical Damage with Hits is Lucky
- Final Strikes can be performed twice in succession

*No thrust, however practised, could match the certainty of one guided by the ancestors.*

#### Weapon Mastery: Malice
- Hits with Empowered Attacks Impale
- Ambushing Hits inflict Corrupted Blood equal to 30% of Damage
- +5 to Maximum Darkness

*There's an art to stabbing someone in the back. Their suffering is your canvas.*

#### Weapon Mastery: Consideration
- +15% to Block chance
- 10% increased Spirit
- Fissures Branch an additional time

*Mastery is more than practising the strike. You must also hone your mind.*

#### Weapon Mastery: Bombardment
- Repeatable Attacks have 20% chance to Repeat an additional time
- Projectiles have 50% additional chance to Chain
- Targets can be affected by +1 of your Poisons at the same time

*Your calloused hands move seamlessly in time, as your sharp eyes mark each target.*

#### Weapon Mastery: Determination
- Intimidate enemies in your Presence on kill
- Parried Debuff lasts for an additional +1 second
- Your Strikes are Vampirically Boosted once every 6 seconds

*The best weapon in the arena is your own resolve. Become the champion you were meant to be.*
