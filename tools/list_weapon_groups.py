from collections import OrderedDict
import compile.ini
from os import path

WEAPON_GROUPS = {}

def parse_loadout_config(filename: str):
	config = compile.ini.get_from_file(filename)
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
			if weapon not in WEAPON_GROUPS:
				WEAPON_GROUPS[weapon] = []
			if ship not in WEAPON_GROUPS[weapon]:
				WEAPON_GROUPS[weapon].append(ship)
	# for section in config
# def parse_loadout_config()

parse_loadout_config('ini_original/DATA/SHIPS/loadouts.ini')
parse_loadout_config('ini_original/DATA/SHIPS/loadouts_special.ini')
parse_loadout_config('ini_original/DATA/SHIPS/loadouts_utility.ini')

WEAPON_GROUPS = OrderedDict(sorted(WEAPON_GROUPS.items()))
for weapon_group, fighters in WEAPON_GROUPS.items():
	print(f"{weapon_group} = {', '.join(fighters)}")