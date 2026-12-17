from . import infocard
from . import item
import jinja2
from . import stats

def setup_environment():
    jinja = jinja2.Environment(
        extensions=['jinja2.ext.do', 'jinja2.ext.loopcontrols'],
        loader=jinja2.FileSystemLoader('.'),
        lstrip_blocks=True,
        trim_blocks=True,
        undefined=jinja2.StrictUndefined,
    )
    jinja.filters = jinja.filters | {
        'fill_placeholders': stats.fill_placeholders,
    }
    jinja.globals.update(
        calc_stat=stats.calc_stat,
        calc_stats=stats.calc_stats,
        get_infocard_items=infocard.get_infocard_items,
        get_infocard_parameters=infocard.get_infocard_parameters,
        get_infocard_values=infocard.get_infocard_values,
        get_item_by=item.get_item_by,
        get_items_by=item.get_items_by,
    )
    
    return jinja
# def setup_environment()