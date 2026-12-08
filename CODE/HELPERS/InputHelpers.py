from datetime import date
from ipywidgets.widgets import SelectMultiple, DatePicker
from IPython.display import display

def SelectMultipleInput(options : list[str], defaults: list[str] = None):
    x = SelectMultiple(
        options=options,
        value= defaults if defaults else [options[0]]
    )
    display(x)
    return x

def DateInput(default: str):
    x = ""

    if default:
        year, month, day = map(int, default.split('-'))
        x = DatePicker(value = date(year, month, day))
    else:
        x = DatePicker()

    display(x)
    return x
    