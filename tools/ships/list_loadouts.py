from collections import OrderedDict
import compile.ini

ship_loadouts = {}

config = compile.ini.get_from_file('ini_original/DATA/SHIPS/loadouts.ini')

for section in config:
    if 'equip' not in section['config']:
        continue

    loadout_name = section['config']['nickname'][0]
    ship_nick = section['config']['archetype'][0]
    
    for equip_line in section['config']['equip']:
        if not equip_line.endswith('HpShield01'):
            continue

        shield, _ = equip_line.split(', ', 1)
        if ship_nick not in ship_loadouts:
            ship_loadouts[ship_nick] = []

        ship_loadouts[ship_nick].append((loadout_name, shield))
# for section in config

ship_loadouts = OrderedDict(sorted(ship_loadouts.items()))
for ship, loadouts in ship_loadouts.items():
    print(ship, ':', loadouts)