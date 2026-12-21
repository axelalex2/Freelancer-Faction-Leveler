from collections import OrderedDict
import compile.ini

ship_equips = {}

config = compile.ini.get_from_file('ini_original/DATA/EQUIPMENT/goods.ini')
for section in config:
    if section['config']['category'][0] != 'ship':
        continue

    package_name = section['config']['nickname'][0]
    for addon_line in section['config']['addon']:
        if 'HpShield01' not in addon_line:
            continue

        shield, _ = addon_line.split(', ', 1)
        ship_equips[package_name] = shield
# for section in config

ship_equips = OrderedDict(sorted(ship_equips.items()))
for ship, equip in ship_equips.items():
    print(ship, ':', equip)