import re
from itertools import product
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

            # print(f"{buttons_pressed}: 0 -> {display}")
            numbers_reached.add(int(display))

        total_sum = 0
        for number in numbers_reached:
            total_sum += int(number)
        print(total_sum)


def press_all_buttons(buttons_functions: List[Callable[[str], str]], to_visit: Set[str], already_visited: Set[str]) -> None:
    while len(to_visit) > 0:
        next = to_visit.pop()
        next_displays = set(filter(lambda x: len(x) <= 4 and x not in already_visited, [button_function(next) for button_function in buttons_functions]))
        to_visit.update(next_displays)
        already_visited.add(next)


def part_2():
    import sys
    sys.setrecursionlimit(3000)

    with (open('resources/05.txt') as file):
        commands = file.readline().split(" ")
        button_functions = [parser(command) for command in commands]
        already_visited = set()
        to_visit = set()
        to_visit.add("0")
        press_all_buttons(button_functions, to_visit, already_visited)

        total_sum = 0
        for number in already_visited:
            total_sum += int(number)
        print(total_sum)

part_1()
part_2()