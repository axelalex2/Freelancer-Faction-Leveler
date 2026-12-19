import compile.csv
import compile.jinja
import compile.stats
import compile.yaml
from datetime import datetime
import re

def render_xml_script(config, stats):
    today = datetime.today()
    today_long = today.strftime('%Y-%m-%d %H:%M:%S.%f')

    variables = {
        'CONFIG': config,
        'STATS': stats,
        'TODAY_LONG': today_long,
    }

    jinja = compile.jinja.setup_environment()
    template = jinja.get_template('templates/script.xml.jinja')
    render = template.render(variables)
    render = re.sub(r"\n\n+", "\n\n", render)
    render = "\n".join([line.strip() for line in render.split("\n")])

    with open('build/script.xml', 'w') as file:
        file.write(render)
# def render_xml_script()

config = {
    'main': compile.yaml.get_yaml_from_file('config/main.yaml'),
    'ships': {
        'gunboats': compile.yaml.get_yaml_from_file('config/ships/gunboats.yaml'),
        'player':   compile.yaml.get_yaml_from_file('config/ships/player.yaml'),
    },
}
stats = {
    'ships': {
        'gunboats': {
            'balances': compile.csv.get_csv_from_file('stats/ships/gunboats/balances.csv'),
            'original': compile.csv.get_csv_from_file('stats/ships/gunboats/original.csv'),
            'wings':    compile.csv.get_csv_from_file('stats/ships/gunboats/wings.csv'),
        },
        'player': {
            'balances': compile.csv.get_csv_from_file('stats/ships/player/balances.csv'),
            'original': compile.csv.get_csv_from_file('stats/ships/player/original.csv'),
            'wings':    compile.csv.get_csv_from_file('stats/ships/player/wings.csv'),
        },
    }
}

stats['ships']['player']['original'] = compile.stats.apply_stat_types(config['ships']['player'], stats['ships']['player']['original'])

render_xml_script(config, stats)