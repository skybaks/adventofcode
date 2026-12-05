import itertools
from collections.abc import Callable
from functools import partial

def btn_number(num: int, value: int) -> int:
    return (value * 10) + num

def btn_multiply(num: int, value: int) -> int:
    return value * num

def btn_divide(num: int, value: int) -> int:
    return value // num

def btn_replace(frm: str, to: str, value: int) -> int:
    return int(str(value).replace(frm, to))

def btn_octalize(value: int) -> int:
    return int(oct(value)[2:])

def btn_backspace(value: int) -> int:
    return value // 10

if __name__ == "__main__":
    with open("input.txt") as handle:
        contents = handle.read().strip()
    buttons: list[Callable[[int], int]] = []
    for elem in contents.split('['):
        btn = elem.strip().strip(']').strip()
        if not btn:
            continue
        if btn == 'bksp':
            buttons.append(btn_backspace)
        elif btn == 'oct':
            buttons.append(btn_octalize)
        elif '->' in btn:
            val1, val2 = btn.split('->')
            buttons.append(partial(btn_replace, val1, val2))
        elif btn.startswith('/'):
            buttons.append(partial(btn_divide, int(btn[1:])))
        elif btn.startswith('*'):
            buttons.append(partial(btn_multiply, int(btn[1:])))
        else:
            buttons.append(partial(btn_number, int(btn)))
    all_values: set[int] = set()
    for seq in itertools.product(buttons, buttons, buttons):
        value = 0
        for seq_func in seq:
            value = seq_func(value)
        all_values.add(value)
    print(sum(all_values))