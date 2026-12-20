from glob import glob
from os import path
import yaml

def _parse(y) -> dict:
	return yaml.safe_load(y)

def get_yaml_from_file(file_name: str) -> dict:
	with open(file_name, 'r') as file:
		return _parse(file)
	
def get_yamls_from_folder(folder_name: str) -> dict:
	yamls = {}
	for file_name in glob(folder_name + '/*.yaml'):
		file_name_no_ext = path.basename(file_name).removesuffix('.yaml')
		yamls[file_name_no_ext] = get_yaml_from_file(file_name)

	return yamls
# def get_yamls_from_folder()