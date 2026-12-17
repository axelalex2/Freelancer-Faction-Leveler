from collections import OrderedDict
import compile.ini
from os import path

loadouts_file = path.dirname(__file__) + '/../ini_original/DATA/SHIPS/loadouts.ini'
config = compile.ini.get_from_file(loadouts_file)

weapon_groups = {}

for section in config:
	if section['name'] != 'Loadout':
		continue

	loadout = section['config']
	nickname = loadout['nickname'][0]
	ship = loadout['archetype'][0]
	if 'equip' not in loadout:
		continue

	weapons = [e.split(',', 2)[0] for e in loadout['equip'] if '_gun' in e or '_turret' in e]
	weapons = list(set(weapons))
	for weapon in weapons:
		if weapon not in weapon_groups:
			weapon_groups[weapon] = []
		if ship not in weapon_groups[weapon]:
			weapon_groups[weapon].append(ship)
# for section in config

weapon_groups = OrderedDict(sorted(weapon_groups.items()))
for weapon_group, fighters in weapon_groups.items():
	print(f"{weapon_group} = {', '.join(fighters)}")