from typing import List


def construct_map() -> List[List[str]]:
    map = list()
    with open('resources/03.txt') as file:
        for row in file:
            map.append(row.strip())
    return map

def squares_found(square_size: int, map: List[List[str]]) -> int:
    squares_found = 0
    for y in range(len(map)):
        for x in range(len(map[0])):
            # Out of bounds
            if x+square_size >= len(map[0]) or y+square_size >= len(map):
                break

            top_left = map[y][x]
            top_right = map[y][x+square_size]
            bottom_right = map[y+square_size][x+square_size]
            bottom_left = map[y+square_size][x]
            if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                squares_found += 1
    return squares_found

def part_1():
    map = construct_map()
    total_squares = 0

    for square_size in range(1, len(map)):
        total_squares += squares_found(square_size, map)
    print(total_squares)


def squares_found_including_rotation(square_size: int, map: List[List[str]]) -> int:
    squares_found = 0
    for y in range(len(map)):
        for x in range(len(map[0])):
            for rotation in range(square_size):
                # Out of bounds
                if x+square_size >= len(map[0]) or y+square_size >= len(map):
                    break

                top_left = map[y][x+rotation]
                top_right = map[y+rotation][x+square_size]
                bottom_right = map[y+square_size][x+square_size-rotation]
                bottom_left = map[y+square_size-rotation][x]
                if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                    squares_found += 1
    return squares_found



def part_2():
    map = construct_map()
    total_squares = 0

    for square_size in range(1, len(map)):
        total_squares += squares_found_including_rotation(square_size, map)
    print(total_squares)


part_1()
part_2()