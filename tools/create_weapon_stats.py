import compile.ini
import csv
import re

WEAPON_TYPE_ALIASES = {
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

WEAPON_TYPE_PARAMS = {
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

def determine_weapon_type(nickname: str) -> str:
    weapon_type_ind = re.search('|'.join(WEAPON_TYPE_ALIASES.keys()), nickname)
    if weapon_type_ind is None:
        raise ValueError(f'Could not determine weapon_type_ind of "{nickname}"')

    return WEAPON_TYPE_ALIASES[weapon_type_ind[0]]
# def determine_weapon_type()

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
# def parse_any()

gun_stats = {}
mine_stats = {}
missile_stats = {}

weapon_type = None
nickname = None
current_stats = {}

# --- general stats ---
equip_config = compile.ini.get_from_file('ini_original/DATA/EQUIPMENT/weapon_equip.ini')

for section in reversed(equip_config):
    if section['name'] in ['Gun', 'MineDropper']:
        if weapon_type is not None:
            exec(f'{weapon_type}_stats[nickname] = current_stats')

        nickname = section['config']['nickname'][0]
        weapon_type = determine_weapon_type(nickname)
        current_stats = {}
    # if section['name'] == 'Gun'

    if weapon_type is not None:
        current_stats = parse_any(current_stats, section, WEAPON_TYPE_PARAMS[weapon_type])
# for section in reversed(equip_config)

if weapon_type is not None:
    exec(f'{weapon_type}_stats[nickname] = current_stats')
# --- general stats ---

# --- prices ---
good_config = compile.ini.get_from_file('ini_original/DATA/EQUIPMENT/weapon_good.ini')

for section in good_config:
    nickname = section['config']['nickname'][0]
    weapon_type = determine_weapon_type(nickname)
    if nickname.endswith('_ammo'):
        nickname = nickname.removesuffix('_ammo')
        exec(f"{weapon_type}_stats[nickname]['ammo_price'] = section['config']['price'][0]")
    else:
        exec(f"{weapon_type}_stats[nickname]['weapon_price'] = section['config']['price'][0]")
        exec(f"{weapon_type}_stats[nickname]['good_ids_name'] = section['config']['ids_name'][0]")
        exec(f"{weapon_type}_stats[nickname]['good_ids_info'] = section['config']['ids_info'][0]")
# for section in good_config
# --- prices ---

# --- buy requirements ---
market_config = compile.ini.get_from_file('ini_original/DATA/EQUIPMENT/market_misc.ini')

for section in market_config:
    if 'MarketGood' not in section['config']:
        continue

    for market_good_line in section['config']['MarketGood']:
        nickname, rank, trust, _ = market_good_line.split(', ', 3)
        try:
            weapon_type = determine_weapon_type(nickname)
            if nickname.endswith('_ammo'):
                nickname = nickname.removesuffix('_ammo')
                exec(f"{weapon_type}_stats[nickname]['ammo_rank'] = rank")
                exec(f"{weapon_type}_stats[nickname]['ammo_trust'] = trust")
            else:
                exec(f"{weapon_type}_stats[nickname]['weapon_rank'] = rank")
                exec(f"{weapon_type}_stats[nickname]['weapon_trust'] = trust")
        except ValueError:
            pass
# for section in market_config
# --- buy requirements ---

def write_csv(file_name: str, gun_params: dict, stats: dict):
    fields = [s + '_' + p  for s, section_params in gun_params.items() for p in section_params]
    fields = fields + [
        'ammo_price', 'ammo_rank', 'ammo_trust',
        'weapon_price', 'weapon_rank', 'weapon_trust',
        'good_ids_name', 'good_ids_info'
    ]
    fields.sort()

    with open(file_name, 'w') as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(stats.values())
# def write_csv()

write_csv('stats/weapons/guns/original.csv', WEAPON_TYPE_PARAMS['gun'], gun_stats)
write_csv('stats/weapons/mines/original.csv', WEAPON_TYPE_PARAMS['mine'], mine_stats)
write_csv('stats/weapons/missiles/original.csv', WEAPON_TYPE_PARAMS['missile'], missile_stats)