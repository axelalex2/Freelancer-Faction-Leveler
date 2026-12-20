import copy
import re

def _apply_stat_type(item: dict, stat_name: str, type: str):
    if type == 'int':
        return int(item[stat_name])

    if type == 'list[int]':
        value = item[stat_name].strip()
        if value == '':
            return []
        return [int(e) for e in value.split(',')]

    raise ValueError(f'No stat type {type} supported')
# def _apply_stat_type()

def apply_stat_types(mod, items: list[dict]) -> list[dict]:
    for stat_name, type in mod['stats']['types'].items():
        for item in items:
            item[stat_name] = _apply_stat_type(item, stat_name, type)
    # for stat_type in mod['stats']['types']
    return items
# def apply_stat_types()

STAT_PROG_STYLES = {
    'lin':    lambda o,b,s:           o + b *s,
    'exp':    lambda o,b,s:           o * b**s,
    'exp100': lambda o,b,s: 100*round(o * b**s / 100.0),
}

def _calc_stat_mod(stat_orig, stat_balance, prog_style: str, steps: int):
    if isinstance(stat_orig, list):
        return [_calc_stat_mod(so, stat_balance, prog_style, steps) for so in stat_orig]

    stat_orig = int(stat_orig)
    if stat_orig < 0:
        return stat_orig

    return int(round(STAT_PROG_STYLES[prog_style](stat_orig, float(stat_balance), int(steps))))
# def _calc_stat_mod()

def _fit_in_range(stat_mod, range):
    if isinstance(stat_mod, list):
        return [_fit_in_range(sm, range) for sm in stat_mod]

    return max(range[0], min(stat_mod, range[1]))
# def _fit_in_range()

def calc_stat(mod, item_stats, level_orig, balances, level_mod) -> dict:
    item_mod_stats = copy.deepcopy(item_stats)
    steps = level_mod['strength'] - level_orig['strength']
    for stat_name, prog_style in mod['stats']['factors'].items():
        if stat_name not in item_stats or stat_name not in balances:
            continue
        
        stat_mod = _calc_stat_mod(item_stats[stat_name], balances[stat_name], prog_style, steps)
        item_mod_stats[stat_name] = _fit_in_range(stat_mod, mod['stats']['ranges'][stat_name])

    return item_mod_stats
# def calc_stat()

def calc_stats(mod, items_stats, level_orig, balances, level_mod) -> list[dict]:
    return [calc_stat(mod, item_stats, level_orig, balances, level_mod) for item_stats in items_stats]

def fill_placeholders(stat: str, item_stats: dict) -> str:
    matches: list[str] = re.findall('<[^>]*<[^<]+>[^<]*>', stat)
    for match in matches:
        match = match[1:-1]
        actual_stat = re.split('<|>', match)[1]
        eval_line = match.replace(f'<{actual_stat}>', 'item_stats[actual_stat]')
        stat = stat.replace(f'<{match}>', eval(eval_line))

    for key, value in item_stats.items():
        stat = stat.replace(f'<{key}>', str(value))

    return stat
# def fill_placeholders()