# 대곤님 쉐도우 덫 캐릭터 PoB 빌드 생성 (2026-12-19, 사용자 제공 장비 텍스트 영문 옮김)
import json,sys,re,base64,zlib,html
TREE='/home/claude/poe2-collaboration/build-references/passive-tree-1.0/'
ITEMS={
'Weapon 1':"""Rarity: RARE
Soul Relic
Lead Trap
Quality: 20
Implicits: 2
Trap Rearm time is 4 seconds
Traps have 100% Surpassing Chance to Rearm
90% increased Physical Damage
Adds 15 to 20 Physical Damage
Adds 18 to 31 Cold Damage
+3 to Level of all Trap Skills
Gain 5 Mana per Enemy Killed
+16 to Dexterity""",
'Helmet':"""Rarity: RARE
Skull Dome
Sorcerous Tiara
Quality: 20
+251 to maximum Life
31% increased Energy Shield
+29 to maximum Life
+145 to maximum Mana
+35% to Cold Resistance
+12 to Intelligence
+23% to Lightning Resistance""",
'Body Armour':"""Rarity: RARE
Rift Mantle
Sacramental Robe
Quality: 20
Implicits: 1
25% increased Energy Shield Recharge Rate
+36% to Lightning Resistance
+22 to maximum Energy Shield
36% increased Energy Shield
+226 to maximum Life
+34 to Spirit
34.4 Life Regeneration per second
+20% to Chaos Resistance
+29 to Intelligence""",
'Amulet':"""Rarity: RARE
Pandemonius 1.0
Lapis Amulet
Implicits: 1
+15 to Intelligence
+91% to Cold Resistance
Hits have 100% chance to treat enemy monster elemental resistance values as inverted
Blind Chilled enemies on Hit""",
'Ring 1':"""Rarity: RARE
Chimera Spiral
Ruby Ring
Implicits: 1
+27% to Fire Resistance
Adds 3 to 6 Cold damage to Attacks
23% increased Cold Damage
+30 to maximum Life
+11% to Fire Resistance
3.2 Life Regeneration per second
Gain 40 Life per Enemy Killed""",
'Ring 2':"""Rarity: RARE
Thorn Keep
Emerald Ring
Implicits: 1
+156 to Accuracy Rating
+79 to maximum Life
34% increased Cold Damage
+47 to Accuracy Rating
+37% to Fire Resistance
+10 to Strength
+28 to Intelligence""",
'Gloves':"""Rarity: RARE
Honour Touch
Pauascale Gloves
Quality: 20
16% increased Armour, Evasion and Energy Shield
Adds 12 to 18 Physical Damage to Attacks
Adds 11 to 19 Cold damage to Attacks
+133 to Accuracy Rating
8.13% of Physical Attack Damage Leeched as Mana
+31% to Lightning Resistance
Gain 2 Life per Enemy Hit with Attacks""",
'Belt':"""Rarity: RARE
Chaos Bond
Ornate Belt
Implicits: 2
Has 2 Charm Slots
15% reduced Charm Charges used
36% increased Flask Life Recovery rate
34 to 36 Physical Thorns damage
+176 to maximum Life
+25% to Cold Resistance
+34% to Fire Resistance
+19 to Strength""",
'Boots':"""Rarity: RARE
Miracle Goad
Elaborate Sandals
Quality: 20
+18% to Lightning Resistance
30% increased Movement Speed
+112 to maximum Life
+82 to maximum Mana
+25% to Fire Resistance
+26 to Intelligence
+25% to Lightning Resistance""",
}
def skills(conc_sup, frz_sup=('Ice Bite II','Deep Freeze','Freeze','Magnified Area II'), dart=('Multishot II','Freeze','Cold Attunement','Elemental Armament II','Impale')):
    groups=[('Concussive Trap',conc_sup),('Freezing Trap',frz_sup),('Herald of Ice',('Magnified Area II','Frozen Spite','Elemental Armament II','Cold Mastery')),('Freezing Mark',('Eternal Mark','Prolonged Duration II','Charged Mark','Cold Mastery'))]
    out=[]
    for i,(a,sups) in enumerate(groups):
        g=f'<Skill enabled="true" label="" mainActiveSkill="1" mainActiveSkillCalcs="1" includeInFullDPS="false">'
        ss='<StatSetIndex grantedEffect="ConcussiveTrapPlayer" index="2"/><StatSetCalcsIndex grantedEffect="ConcussiveTrapPlayer" index="2"/>' if a=='Concussive Trap' else ''
        g+=f'<Gem nameSpec="{a}" level="20" quality="20" enabled="true">{ss}</Gem>'
        for s in sups: g+=f'<Gem nameSpec="{s}" level="20" quality="0" enabled="true"/>'
        out.append(g+'</Skill>')
    return '<Skills activeSkillSet="1"><SkillSet id="1">'+''.join(out)+'</SkillSet></Skills>'
def build(nodes,conc_sup,name='x',level=90,extra_cfg='',attr=('','','')):
    items=''; slots=''
    for i,(sl,t) in enumerate(ITEMS.items(),1):
        items+=f'<Item id="{i}">{html.escape(t)}</Item>'; slots+=f'<Slot name="{sl}" itemId="{i}"/>'
    asc=[n for n in nodes if False]
    cfg=('<Config><Input name="enemyIsBoss" string="Pinnacle"/><Input name="conditionEnemyFrozen" boolean="true"/>'
         '<Input name="conditionEnemyChilled" boolean="true"/><Input name="conditionEnemyRareOrUnique" boolean="true"/>'+extra_cfg+'</Config>')
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<PathOfBuilding2><Build level="{level}" targetVersion="0_1" className="Shadow" ascendClassName="Infiltrator" mainSocketGroup="1"/>'
            f'<Tree activeSpec="1"><Spec title="{name}" treeVersion="1_0" classId="4" ascendClassId="2" secondaryAscendClassId="0" nodes="{",".join(nodes)}" masteryEffects=""><Overrides><AttributeOverride strNodes="{attr[0]}" dexNodes="{attr[1]}" intNodes="{attr[2]}"/></Overrides></Spec></Tree>'
            f'<Items activeItemSet="1">{items}<ItemSet id="1">{slots}</ItemSet></Items>'+skills(conc_sup)+cfg+'</PathOfBuilding2>')
