import compile.jinja
import compile.yaml
from datetime import datetime
import re

def render_xml_script(config, items):
    today = datetime.today()
    today_long = today.strftime('%Y-%m-%d %H:%M:%S.%f')

    variables = {
        'CONFIG': config,
        'ITEMS': items,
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
        'npc':    compile.yaml.get_yaml_from_file('config/ships/npc.yaml'),
        'player': compile.yaml.get_yaml_from_file('config/ships/player.yaml'),
    },
}
items = {
    'ships': {
        'npc':    compile.yaml.get_yamls_from_folder('config/ships/npc/'),
        'player': compile.yaml.get_yamls_from_folder('config/ships/player/'),
    },
}

render_xml_script(config, items)