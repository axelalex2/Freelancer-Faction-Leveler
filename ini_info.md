# Group List

| display name  | short | strength  |
|---------------|-------|-----------|
| Border Worlds | bw    | strong    |
| Bounty Hunter | bh    | medium    |
| Bretonia      | br    | weak      |
| Civilian 1    | cv1   | weakest   |
| Civilian 2    | cv2   | strongest |
| Corsair       | co    | strongest |
| Kusari        | ku    | medium    |
| Liberty       | li    | weakest   |
| Nomad         | no    | medium    |
| Order         | or    | medium    |
| Pirate        | pi    | weak      |
| Rheinland     | rh    | strong    |

Notes:
- shorthands are my own, derived from the INIs
- strength levels are my own, derived from the evaluation of hit_pts

# Ship List

Defined in DATA\SHIPS\shiparch.ini

| ids_info | nickname(s)        | group | display name  |
|----------|--------------------|-------|---------------|
|        1 | RTC_Lifeboat       |       |               |
|    66493 | ge_armored         |       |               |
|    66494 | bh_elite2          | bh    | Hammerhead    |
|    66497 | bh_elite           | bh    | Barracuda     |
|    66500 | bh_fighter         | bh    | Piranha       |
|    66503 | br_battleship      |       |               |
|    66504 | br_destroyer       |       |               |
|    66505 | br_elite           | br    | Crusader      |
|    66508 | br_fighter         | br    | Cavalier      |
|    66511 | br_freighter       | br    | Clydesdale    |
|    66514 | br_gunboat         | br    |               |
|    66515 | bw_elite2          | bw    | Sabre         |
|    66518 | bw_elite           | bw    | Stiletto      |
|    66521 | bw_fighter         | bw    | Dagger        |
|    66524 | bw_freighter       | bw    | Dromedary     |
|    66527 | ge_fighter         | cv1   | Starflier     |
|    66530 | ge_fighter2        | cv1   | Startracker   |
|    66533 | ge_fighter4        | cv2   | Hawk          |
|    66536 | ge_fighter5        | cv2   | Falcon        |
|    66539 | ge_fighter6        | cv2   | Eagle         |
|    66542 | co_elite2          | co    | Titan         |
|    66545 | co_elite           | co    | Centurion     |
|    66548 | co_fighter         | co    | Legionnaire   |
|    66551 | ge_csv             |       |               |
|    66552 | ge_lifter          |       |               |
|    66553 | ku_battleship      |       |               |
|    66554 | ku_destroyer       |       |               |
|    66555 | ku_dragon          | ku    | Blooddragon   |
|    66555 | ku_elite           | ku    | Dragon        |
|    66558 | ku_fighter         | ku    | Drake         |
|    66561 | ku_freighter       | ku    | Drone         |
|    66564 | ku_gunboat         | ku    |               |
|    66565 | li_cruiser         |       |               |
|    66566 | li_dreadnought     |       |               |
|    66567 | li_elite           | li    | Defender      |
|    66570 | li_fighter         | li    | Patriot       |
|    66573 | li_freighter       | li    | Rhino         |
|    66576 | ge_liner           |       |               |
|    66577 | ge_miner           |       |               |
|    66578 | no_battleship      |       |               |
|    66579 | no_fighter         | no    |               |
|    66580 | no_gunboat         | no    |               |
|    66581 | or_elite           | or    | Anubis        |
|    66584 | or_osiris          |       |               |
|    66585 | pi_elite           | pi    | Wolfhound     |
|    66588 | pi_fighter         | pi    | Bloodhound    |
|    66591 | pi_freighter       | pi    | Mule          |
|    66594 | ge_prison          |       |               |
|    66595 | ge_repair          |       |               |
|    66596 | rh_battleship      |       |               |
|    66597 | rh_cruiser         |       |               |
|    66598 | rh_elite           | rh    | Valkyrie      |
|    66601 | rh_fighter         | rh    | Banshee       |
|    66604 | rh_freighter       | rh    | Humpback      |
|    66607 | rh_gunboat         | rh    |               |
|    66609 | ge_train           |       |               |
|    66610 | ge_large_train     |       |               |
|    66611 | ge_transport       |       |               |
|    66612 | ge_large_transport |       |               |
|    66613 | or_elite_msn01     | or    | Anubis Bomber |

Notes:
- all named ships are playable
- armored transports, CSVs, trains etc. are excluded
- battleships and cruisers are not grouped, because they have equal stats
- gunboats are grouped, because they have faction specific stats
- the original stats of grouped ships can be found in items/stats.csv

Duplicate IDs:
- debris_tosser_200           = li_fighter
- ge_armored_nobay            = ge_armored
- ku_dragon                   = ku_elite, red version of the Dragon for the faction "Blooddragons" with higher weapon stats (unplayable?)
- large_transport_m03         = ge_large_transport
- li_elite2                   = Juni's version of the Defender
- li_fighter_indestr          = "indestructable" Patriot, has less hit_pts (10000) than the Sabre (10800)
- li_fighter_King             = King's version of the Patriot (unused in DATA\SHIPS\loadouts.ini)
- mission02_burning_l_elite   = l_elite
- mission02_burning_transport = ge_transport
- msn_playership              = Player's story mode starting Starflier

## Ship Stats

| name                 | values                      | file                            | description                              |
|----------------------|-----------------------------|---------------------------------|------------------------------------------|
| angular_drag         |                             | DATA\SHIPS\shiparch.ini         | drag of rotation (p,y,r)                 |
| capacity             | 1000 to 11900               | DATA\EQUIPMENT\misc_equip.ini   | max energy level of ship                 |
| charge_rate          | 95 to 1190                  | DATA\EQUIPMENT\misc_equip.ini   | energy recovery speed of ship            |
| engine_nickname      |                             | DATA\EQUIPMENT\misc_equip.ini   | engine name of ship                      |
| goods_nickname       |                             | DATA\EQUIPMENT\goods.ini        | name of the item in the shop menu        |
| hit_pts              | 1100 to 12600               | DATA\SHIPS\shiparch.ini         | armor                                    |
| hold_size            | 20 to 275 (freighters)      | DATA\SHIPS\shiparch.ini         | max cargo size                           |
| hp_type              |                             | DATA\SHIPS\shiparch.ini         | defines mountable equipment + class      |
| ids_info             |                             | DATA\SHIPS\shiparch.ini         | ID of full stats card                    |
| ids_info1            |                             | DATA\SHIPS\shiparch.ini         | ID of ship description text (?)          |
| ids_info2            | 66608                       | DATA\SHIPS\shiparch.ini         | ID of ship stat parameters               |
| ids_info3            |                             | DATA\SHIPS\shiparch.ini         | ID of ship stat values                   |
| ids_name             |                             | DATA\SHIPS\shiparch.ini         | ID of ship name                          |
| linear_drag          |                             | DATA\SHIPS\shiparch.ini         | drag coefficient                         |
| marketgood_name      |                             | DATA\EQUIPMENT\market_ships.ini | ID of ship and addons to buy from dealer |
| mass                 | 50 to 1000                  | DATA\SHIPS\shiparch.ini         | mass of the ship                         |
| nanobot_limit        | - / 10 to 73                | DATA\SHIPS\shiparch.ini         | max nanobots                             |
| nudge_force          |                             | DATA\SHIPS\shiparch.ini         | collision force                          |
| price                | 1000 to 658000              | DATA\EQUIPMENT\goods.ini        | price to pay at ship dealer              |
| rank                 | - / 0 to 32                 | DATA\EQUIPMENT\market_ships.ini | minimum rank required to buy             |
| rotation_inertia     |                             | DATA\SHIPS\shiparch.ini         | rotation continuation force (p,y,r)      |
| shield_battery_limit | - / 10 to 73                | DATA\SHIPS\shiparch.ini         | max shield batteries                     |
| shield_link          |                             | DATA\SHIPS\shiparch.ini         | ?                                        |
| steering_torque      |                             | DATA\SHIPS\shiparch.ini         | steering strength (p,y,r)                |
| strafe_force         | - / 20000                   | DATA\SHIPS\shiparch.ini         | force on strafe movement                 |
| strafe_power_usage   | - / 2                       | DATA\SHIPS\shiparch.ini         | power used to strafe                     |
| type                 | FIGHTER, FREIGHTER, GUNBOAT | DATA\SHIPS\shiparch.ini         | ?                                        |

Notes:
- hp_type
  - "hp_gun_special_1 = HpWeapon01, HpWeapon02" means gun class 1 equippable on weapon port 1 and 2
  - if lower levels of gun and shield classes are not defined, they cannot be equipped
  - hp_torpedo_special_1 = Torpedo, hp_torpedo_special_2 = Cruise Disruptor, grouped ships have only one mount point at most, hence "CD/T"
- ids_info (for all playable ships, others do not define it)
  - ids_info1 = ids_info + 1
  - ids_info2 = 66608
  - ids_info3 = ids_info + 2
- linear_drag = 1, for all playable ships
- rank is the 2nd parameter of the "marketgood" parameter list

## CollisionGroup Stats
| name              | values | description                                              |
|-------------------|--------|----------------------------------------------------------|
| child_impulse     |        | ?                                                        |
| (group_)dmg_obj   |        | references the nickname of the separated "[Simple]" part |
| hit_pts           |        | threshold of hits the part can take                      |
| mass              |        | mass of the separable part                               |
| parent_impulse    |        | ?                                                        |
| root_health_proxy |        | ?                                                        |
| type              |        | ?                                                        |

Notes:
- CollisionGroups always apply to the ship defined directly above
- Nomad ships do not have CollisionGroups
- Pirate ships do not define dmg_obj, other parameters are not unique enough to identify the CollisionGroups

# Weapons

Defined in DATA\EQUIPMENT\weapon_equip.ini

How Weapons are defined:
- [Motor] defines the motor of rockets/torpedos
- [Explosion] defines the damage the ammo inflicts upon impact
- [Munition]/[Mine] defines the behavior of the ammo during flight
- [Gun]/[MineDropper] defines the ammo launcher itself