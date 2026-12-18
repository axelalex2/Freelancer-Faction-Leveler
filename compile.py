import compile.csv
import compile.jinja
import compile.stats
import compile.yaml
from datetime import datetime

def render_xml_script(config_main, config_ships, stats):
    today = datetime.today()
    today_long = today.strftime('%Y-%m-%d %H:%M:%S.%f')

    variables = {
        'CONFIG_MAIN': config_main,
        'CONFIG_SHIPS': config_ships,
        'STATS': stats,
        'TODAY_LONG': today_long,
    }

    jinja = compile.jinja.setup_environment()
    template = jinja.get_template('templates/script.xml.jinja')
    render = template.render(variables)
    render = "\n".join([line.strip() for line in render.split("\n")])

    with open('build/script.xml', 'w') as file:
        file.write(render)
# def render_xml_script()

config_main = compile.yaml.get_yaml_from_file('config/main.yaml')
config_ships = compile.yaml.get_yaml_from_file('config/ships.yaml')
ships_original = compile.csv.get_csv_from_file('stats/ships/original.csv')
ships_original = compile.stats.apply_stat_types(config_ships, ships_original)

stats = {
    'ships': {
        'balances': compile.csv.get_csv_from_file('stats/ships/balances.csv'),
        'original': ships_original,
        'wings': compile.csv.get_csv_from_file('stats/ships/wings.csv'),
    },
}

render_xml_script(config_main, config_ships, stats)