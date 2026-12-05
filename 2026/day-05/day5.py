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

    # max possible value=9999
    # would it be possible to reverse the button operation and then just test
    # every value?
    # - seems hard. undoing backspace would mean inventing a number?
    # this is one of those branching trees
    # - start going down a path, saving results. cut off when hit max
    def press_buttons(value: int)->None:
        for button in buttons:
            new_value = button(value)
            if new_value > 9999 or new_value in all_values:
                continue
            all_values.add(new_value)
    # Start with every value we have already reached. press buttons on those
    # to find new values. retest until we dont find any new values
    while True:
        last_len = len(all_values)
        for value in list(all_values):
            press_buttons(value)
        if len(all_values) == last_len:
            break
    print(sum(all_values))
