from collections import OrderedDict
import compile.ini
from os import path

weapon_market = {}

market_misc = path.dirname(__file__) + '/../ini_original/DATA/EQUIPMENT/market_misc.ini'
config = compile.ini.get_from_file(market_misc)

for section in config:
	if 'MarketGood' not in section['config']:
		continue

	for market_good_line in section['config']['MarketGood']:
		item, rank, trust, _ = market_good_line.split(', ', 3)
		if item not in weapon_market:
			weapon_market[item] = {'ranks': [], 'trusts': []}

		weapon_market[item]['ranks'].append(rank)
		weapon_market[item]['trusts'].append(trust)
# for section in config

weapon_market = OrderedDict(sorted(weapon_market.items()))
for item, stats in weapon_market.items():
	print('-', item, 'ranks:', list(set(stats['ranks'])), 'trusts:', list(set(stats['trusts'])))