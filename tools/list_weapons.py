import compile.ini
from os import path
import re

loadouts_file = path.dirname(__file__) + '/../ini_original/DATA/EQUIPMENT/weapon_equip.ini'
config = compile.ini.get_from_file(loadouts_file)

cruise_disruptors = {}
guns = {}
mines = {}
missiles = {}
torpedos = {}
turrets = {}

def parse_cruise_disruptor(stats: dict, section: dict) -> dict:
    return stats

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
gun_type_aliases = {
    'cruise_disruptor': 'cruise_disruptor',
    'gun': 'gun',
    'mine': 'mine',
    'missile': 'missile',
    'mlauncher': 'missile',
    'torpedo': 'torpedo',
    'turret': 'turret',
}
nickname = None
stats = {}

for section in reversed(config):
    if section['name'] == 'Gun':
        if gun_type is not None:
            exec(f'{gun_type}s[nickname] = stats')

        nickname = section['config']['nickname'][0]
        gun_type_ind = re.search('|'.join(gun_type_aliases.keys()), nickname)
        if gun_type_ind is None:
            raise ValueError(f'Could not determine gun_type_ind of "{nickname}"')
        
        gun_type = gun_type_aliases[gun_type_ind[0]]
        stats = {}
    # if section['name'] == 'Gun'

    exec(f'stats = parse_{gun_type}(stats, section)')
# for section in reversed(config)

if gun_type is not None:
    exec(f'{gun_type}s[nickname] = stats')