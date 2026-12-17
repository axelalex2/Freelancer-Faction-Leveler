def _parse(ini) -> list:
    sections = []
    section_name = None
    config = {}

    for line in ini:
        line = line.rstrip()
        if line == '':
            continue

        if line.startswith('[') and line.endswith(']'):
            if config != {}:
                sections.append({'name': section_name, 'config': config})
            
            config = {}
            section_name = line.removeprefix('[').removesuffix(']')
            continue

        k, v = line.split('=', 2)
        k, v = k.strip(), v.strip()
        if k not in config:
            config[k] = []
        
        config[k].append(v)
    # for line in file

    if config != {}:
        sections.append({'name': section_name, 'config': config})

    return sections
# def _parse_ini

def get_from_file(file_name: str) -> list:
    with open(file_name, 'r') as file:
        return _parse(file)
# def get_from_file()