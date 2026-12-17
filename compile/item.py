def get_item_by(items: list[dict], field: str, value) -> dict:
    for item in items:
        if item[field] == value:
            return item
        
    raise KeyError(f'Could not find item with field "{field}" = {value}')
# def get_item_by()

def get_items_by(items: list[dict], field: str, value) -> list[dict]:
    i = []
    for item in items:
        if item[field] == value:
            i.append(item)
    return i
# def get_items_by()