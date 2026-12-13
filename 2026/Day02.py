from typing import Dict

PATTERN = 'roygbv'

def distance(current_char: str, target_char: str) -> int:
    distance = PATTERN.index(target_char) - PATTERN.index(current_char)
    return distance if distance > 0 else distance + len(PATTERN)


def part_1():
    with open('resources/02.txt') as file:
        program = file.readline()
    current_char = PATTERN[0]
    total_distance = 0

    for char in program:
        total_distance += distance(current_char, char)
        current_char = char
    print(total_distance)


def construct_distance_map() -> Dict[str, Dict[str, int]]:
    distances = dict()
    for char1 in PATTERN:
        submap = dict()
        for char2 in PATTERN:
            submap[char2] = distance(char1, char2)
        distances[char1] = submap
    return distances

def part_2():
    with open('resources/02.txt') as file:
        program = file.readline()

    counters = dict()
    for char in PATTERN:
        counters[char] = 0

    for char in program:
        counters[char] += 1

    distance_map = construct_distance_map()
    current_char = PATTERN[0]
    total_distance = 0
    for _ in range(len(program)):
        sorted_distances = sorted(distance_map[current_char].items(), key=lambda x: x[1], reverse=True)
        for (target_char, distance) in sorted_distances:
            if (counters[target_char] > 0):
                counters[target_char] -= 1
                current_char = target_char
                total_distance += distance
                break
    print(total_distance)


part_1()
part_2()