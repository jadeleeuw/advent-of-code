import re
from itertools import permutations, product, combinations_with_replacement
from math import floor
from typing import Callable, List, Set


def parser(command: str) -> Callable[[str], str]:
    digits = re.findall("\\d+", command)
    for digit in digits:
        command = command.replace(digit, "", 1)

    digits = [int(x) for x in digits]
    match command:
        case "[]":
            return lambda display: (display + str(digits[0])).lstrip("0")
        case "[*]":
            return lambda display: str(int(display) * digits[0])
        case "[/]":
            return lambda display: str(floor(int(display) / digits[0]))
        case "[->]":
            return lambda display: display.replace(str(digits[0]), str(digits[1]))
        case "[oct]":
            return lambda display: oct(int(display))[2:]
        case "[bksp]":
            return lambda display: display[:-1] if len(display) > 1 else "0"


def part_1():
    with (open('resources/05.txt') as file):
        commands = file.readline().split(" ")
        all_possible_permutations = list()
        all_possible_permutations += list(product(commands, repeat=1))
        all_possible_permutations += list(product(commands, repeat=2))
        all_possible_permutations += list(product(commands, repeat=3))

        numbers_reached = set()
        for buttons_pressed in all_possible_permutations:
            button_functions = [parser(command) for command in buttons_pressed]
            display = "0"
            for button_function in button_functions:
                display = button_function(display)

            print(f"{buttons_pressed}: 0 -> {display}")
            numbers_reached.add(int(display))

        total_sum = 0
        for number in numbers_reached:
            total_sum += int(number)
        print(total_sum)



def press_all_buttons(button_functions: List[Callable[[str], str]], current_display: str, displays_already_seen: Set[str]) -> None:
    all_seen = set(displays_already_seen)
    for button_function in button_functions:
        new_display = button_function(current_display)

        if len(new_display) <= 4 and new_display not in all_seen:
            print(new_display)
            all_seen.add(new_display)
            press_all_buttons(button_functions, new_display, all_seen)


def part_2():
    with (open('resources/05.txt') as file):
        commands = file.readline().split(" ")
        button_functions = [parser(command) for command in commands]
        displays_seen = set()
        press_all_buttons(button_functions, "0", displays_seen)

        total_sum = 0
        for number in displays_seen:
            total_sum += int(number)
        print(total_sum)

# part_1()
part_2()