import yaml

def _parse(y) -> dict:
	return yaml.safe_load(y)

def get_yaml_from_file(file_name: str) -> dict:
	with open(file_name, 'r') as file:
		return _parse(file)