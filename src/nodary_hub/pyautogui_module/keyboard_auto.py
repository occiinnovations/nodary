import pyautogui as pyg

PY_AUTO_GUI_CONTROL_DICT = {

    25: (lambda: pyg.press('enter'), "enter"),
    26: (lambda: pyg.press('f1'), "f1"),

    27: (lambda: pyg.press('ctrl'), "ctrl"),
    28: (lambda: pyg.press('ctrlleft'), "ctrlleft"),
    29: (lambda: pyg.press('ctrlright'), "ctrlright"),

    30: (lambda: pyg.press('alt'), "alt"),
    31: (lambda: pyg.press('shift'), "shift"),
    32: (lambda: pyg.press('win'), "win"),

    33: (lambda: pyg.press('up'), "up"),
    34: (lambda: pyg.press('down'), "down"),
    35: (lambda: pyg.press('right'), "right"),
    36: (lambda: pyg.press('left'), "left"),

    37: (lambda: pyg.hotkey('ctrl', 'c'), "ctrl+c"),
    38: (lambda: pyg.hotkey('ctrl', 'v'), "ctrl+v"),

    39: (lambda: pyg.hotkey('ctrl', '0'), "ctrl+0"),
    40: (lambda: pyg.hotkey('ctrl', '1'), "ctrl+1"),
    41: (lambda: pyg.hotkey('ctrl', '2'), "ctrl+2"),
    42: (lambda: pyg.hotkey('ctrl', '3'), "ctrl+3"),
    43: (lambda: pyg.hotkey('ctrl', '4'), "ctrl+4"),
    44: (lambda: pyg.hotkey('ctrl', '5'), "ctrl+5"),
    45: (lambda: pyg.hotkey('ctrl', '6'), "ctrl+6"),
    46: (lambda: pyg.hotkey('ctrl', '7'), "ctrl+7"),
    47: (lambda: pyg.hotkey('ctrl', '8'), "ctrl+8"),
    48: (lambda: pyg.hotkey('ctrl', '9'), "ctrl+9"),

    49: (lambda: pyg.press('f2'), "f2"),
    50: (lambda: pyg.press('f3'), "f3"),
    51: (lambda: pyg.press('f4'), "f4"),
    52: (lambda: pyg.press('f5'), "f5"),
    53: (lambda: pyg.press('f6'), "f6"),
    54: (lambda: pyg.press('f7'), "f7"),
    55: (lambda: pyg.press('f8'), "f8"),
    56: (lambda: pyg.press('f9'), "f9"),
    57: (lambda: pyg.press('f10'), "f10"),
    58: (lambda: pyg.press('f11'), "f11"),
    59: (lambda: pyg.press('f12'), "f12"),

    60: (lambda: pyg.hotkey('ctrl', 'shift', 't'), "ctrl+shift+t"),
    61: (lambda: pyg.hotkey('ctrl', 'shift', 's'), "ctrl+shift+s"),
    62: (lambda: pyg.hotkey('ctrl', 's'), "ctrl+s")

}
