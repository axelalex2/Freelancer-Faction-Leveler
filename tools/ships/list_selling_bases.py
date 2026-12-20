from collections import OrderedDict
import compile.ini

ship_bases = {}

config = compile.ini.get_from_file('ini_original/DATA/EQUIPMENT/market_ships.ini')
for section in config:
    if 'marketgood' not in section['config']:
        continue

    base = section['config']['base'][0]
    for market_good_line in section['config']['marketgood']:
        if not market_good_line.endswith('-1, 1, 1, 0, 1, 1'):
            continue

        ship, _ = market_good_line.split(', ', 1)
        if ship not in ship_bases:
            ship_bases[ship] = []

        ship_bases[ship].append(base)
# for section in config

ship_bases = OrderedDict(sorted(ship_bases.items()))
for ship, bases in ship_bases.items():
    print('-', ship, bases)