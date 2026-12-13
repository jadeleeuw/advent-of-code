from collections import defaultdict


def part_1():
    tangled_lights = defaultdict(list)
    with open('./resources/06.txt') as file:
        for line in file.readlines():
            splitted = line.split("-")
            light_id = int(splitted[0])
            connected_lights = [int(light) for light in splitted[1].split(",")]

            # Add the lights both ways
            tangled_lights[light_id] = connected_lights
            for cl in connected_lights:
                tangled_lights[cl].append(light_id)

    while len(tangled_lights) > 1:
        print(tangled_lights)
        deleted_lights = []
        for light in tangled_lights:
            # Remove outermost edges
            if len(tangled_lights[light]) < 4:
                # for cl in tangled_lights[light]:
                #     if cl in tangled_lights:
                #         c = filter(lambda  x: x != light, tangled_lights[cl])
                #         tangled_lights[cl] = list(c)

                copy = dict(tangled_lights)
                print(f"deleting {light}")
                del copy[light]
                tangled_lights = copy
                deleted_lights.append(light)

        print(deleted_lights)
        for deleted_light in deleted_lights:
            if deleted_light in tangled_lights:
                c = filter(lambda  x: x != deleted_light, tangled_lights[deleted_light])
                tangled_lights[cl] = list(c)

    for (light_id, connected_lights) in tangled_lights.items():
        print(f"light_id={light_id} connected_lights: {connected_lights}")


part_1()