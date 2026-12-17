INFOCARD_PARAMETERS_FN = {
    '# Guns/Turrets':
        lambda s: '/'.join([str(len(s[p])) for p in ['gun_classes', 'turret_classes']]),
    'Max. Class Guns/Turrets/Shield':
        lambda s: '/'.join([str(max(s[p])) if s[p] else '-' for p in ['gun_classes', 'turret_classes']] + [str(s['shield_class'])]),
    'Armor':
        lambda s: s['hit_pts'],
    'Max. Nanobots/Batteries':
        lambda s: '/'.join([str(s[p]) for p in ['bots', 'bats']]),
    'Energy':
        lambda s: f'{s['energy_max']} (+ {s['energy_recovery']}/s)',
    'Cargo Space':
        lambda s: s['cargo'],
    'Additional Equipment':
        lambda s: s['add_equip'],
}

def get_infocard_items(s: dict) -> list[tuple[str, str]]:
    return [(k, f(s)) for k, f in INFOCARD_PARAMETERS_FN.items()]

def get_infocard_parameters() -> list[str]:
    return list(INFOCARD_PARAMETERS_FN.keys())

def get_infocard_values(s: dict) -> list[str]:
    return [f(s) for f in INFOCARD_PARAMETERS_FN.values()]