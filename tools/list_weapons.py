import compile.ini
import csv
from os import path
import re

file = path.dirname(__file__) + '/../ini_original/DATA/EQUIPMENT/weapon_equip.ini'
config = compile.ini.get_from_file(file)

gun_stats = {}
mine_stats = {}
missile_stats = {}

def parse_any(stats: dict, section: dict, params: dict) -> dict:
    section_name = section['name'].lower()
    if section_name not in params:
        return stats

    for param in params[section_name]:
        if param not in section['config']:
            stats[section_name + '_' + param] = '-'
        else:
            stats[section_name + '_' + param] = section['config'][param][0]

    return stats

gun_type_aliases = {
    'cruise_disruptor': 'missile',
    'gun': 'gun',
    # needs to be listed separately and before 'mine', otherwise miner_turrets are considered mines
    'miner_turret': 'gun',
    'mine': 'mine',
    'missile': 'missile',
    'mlauncher': 'missile',
    'torpedo': 'gun',
    'turret': 'gun',
}
gun_type_params = {
    'gun': {
        'gun':  [
            'nickname', 'ids_name', 'ids_info', 'hit_pts',
            'volume', 'mass', 'power_usage', 'refire_delay',
            'muzzle_velocity', 'toughness', 'flash_radius', 'turn_rate',
        ],
        'munition': [
            'nickname', 'hp_type', 'hit_pts', 'hull_damage',
            'energy_damage', 'lifetime', 'mass', 'volume',
        ],
    },
    'mine': {
        'minedropper':  [
            'nickname', 'ids_name', 'ids_info', 'hit_pts', 'volume',
            'mass', 'power_usage', 'refire_delay', 'muzzle_velocity', 'toughness',
        ],
        'mine': [
            'nickname', 'units_per_container', 'hit_pts', 'detonation_dist',
            'lifetime', 'ids_name', 'ids_info', 'mass', 'volume',
            'owner_safe_time', 'linear_drag', 'seek_dist','top_speed', 'acceleration',
        ],
        'explosion': [
            'nickname', 'lifetime', 'strength', 'radius',
            'hull_damage', 'energy_damage', 'impulse'
        ],
    },
    'missile': {
        'gun':  [
            'nickname', 'ids_name', 'ids_info', 'hit_pts',
            'volume', 'mass', 'power_usage', 'refire_delay',
            'muzzle_velocity', 'toughness', 'turn_rate',
        ],
        'munition': [
            'nickname', 'hp_type', 'hit_pts', 'detonation_dist',
            'lifetime', 'time_to_lock', 'seeker_range', 'seeker_fov_deg',
            'max_angular_velocity', 'mass', 'volume',
        ],
        'explosion': [
            'nickname', 'lifetime', 'strength', 'radius',
            'hull_damage', 'energy_damage', 'impulse'
        ],
        'motor': [
            'nickname', 'lifetime', 'accel', 'delay'
        ]
    },
}

gun_type = None
nickname = None
current_stats = {}

for section in reversed(config):
    if section['name'] in ['Gun', 'MineDropper']:
        if gun_type is not None:
            exec(f'{gun_type}_stats[nickname] = current_stats')

        nickname = section['config']['nickname'][0]
        gun_type_ind = re.search('|'.join(gun_type_aliases.keys()), nickname)
        if gun_type_ind is None:
            raise ValueError(f'Could not determine gun_type_ind of "{nickname}"')
        gun_type = gun_type_aliases[gun_type_ind[0]]

        current_stats = {}
    # if section['name'] == 'Gun'

    if gun_type is not None:
        current_stats = parse_any(current_stats, section, gun_type_params[gun_type])
# for section in reversed(config)

if gun_type is not None:
    exec(f'{gun_type}_stats[nickname] = current_stats')

def write_csv(file_name: str, gun_params: dict, stats: dict):
    fields = [s + '_' + p  for s, section_params in gun_params.items() for p in section_params]
    with open(file_name, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(stats.values())

write_csv('guns_original.csv', gun_type_params['gun'], gun_stats)
write_csv('mines_original.csv', gun_type_params['mine'], mine_stats)
write_csv('missiles_original.csv', gun_type_params['missile'], missile_stats)