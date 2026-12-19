from collections import defaultdict


def part_1():
    tangled_lights = defaultdict(set)
    with open('./resources/06.txt') as file:
        for line in file.readlines():
            splitted = line.split("-")
            light_id = int(splitted[0])
            connected_lights = {int(light) for light in splitted[1].split(",")}

            # Add the lights both ways
            tangled_lights[light_id].update(connected_lights)
            for cl in connected_lights:
                tangled_lights[cl].add(light_id)

    tangled_lights = dict(tangled_lights)

    while len(tangled_lights) > 1:
        to_keep = {l: cl for (l, cl) in tangled_lights.items() if len(cl) == 4}
        # Trims connected lights lists of deleted edges
        tangled_lights = {l: [x for x in cl if x in to_keep] for (l, cl) in to_keep.items()}

    print(tangled_lights.popitem())



part_1()