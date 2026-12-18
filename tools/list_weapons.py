import compile.ini
from os import path
import re

loadouts_file = path.dirname(__file__) + '/../ini_original/DATA/EQUIPMENT/weapon_equip.ini'
config = compile.ini.get_from_file(loadouts_file)

guns = {}
mines = {}
missiles = {}
torpedos = {}
turrets = {}

def parse_gun(stats: dict, section: dict) -> dict:
    return stats

def parse_mine(stats: dict, section: dict) -> dict:
    return stats

def parse_missile(stats: dict, section: dict) -> dict:
    return stats

def parse_torpedo(stats: dict, section: dict) -> dict:
    return stats

def parse_turret(stats: dict, section: dict) -> dict:
    return stats

gun_type = None
nickname = None
stats = {}

for section in reversed(config):
    if section['name'] == 'Gun':
        if gun_type is not None:
            exec(f'{gun_type}s[nickname] = stats')

        nickname = section['config']['nickname'][0]
        gun_type_ind = re.search('gun|mine|missile|torpedo|turret', nickname)
        if gun_type_ind is None:
            raise ValueError(f'Could not determine gun_type_ind of "{nickname}"')
        
        gun_type = gun_type_ind[0]
        stats = {}
    # if section['name'] == 'Gun'

    exec(f'stats = parse_{gun_type}(stats, section)')
# for section in reversed(config)

if gun_type is not None:
    exec(f'{gun_type}s[nickname] = stats')