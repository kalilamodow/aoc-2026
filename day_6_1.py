"""
december 6, part 1

First, we create a map of every light to its neighbors! This way, lights on
the outside edge will have 3 neighbors in the corner or 2 neighbors if on the
edge.

Then, we keep shaving off the perimeter (any light with <4 neighbors) by
removing them from the map, until there's only one light left: the center!
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LightId:
    _inner: int

    @staticmethod
    def parse(value: str) -> LightId:
        return LightId(int(value))

    @staticmethod
    def parse_multiple(values: str) -> list[LightId]:
        return list(map(LightId.parse, values.split(",")))

    def __hash__(self):
        return self._inner.__hash__()

    def __repr__(self):
        return str(self._inner)


def create_light_map(input_str: str):
    lights: dict[LightId, set[LightId]] = {}

    for line in input_str.splitlines():
        (light_id_str, connections_str) = line.split("-")
        light_id = LightId.parse(light_id_str)
        connections = LightId.parse_multiple(connections_str)

        if (lst := lights.get(light_id)) is not None:
            for c in connections:
                lst.add(c)
        else:
            lights[light_id] = set(connections)

        for connection in connections:
            if (lst := lights.get(connection)) is not None:
                lst.add(light_id)
            else:
                lights[connection] = {light_id}

    return lights


def main():
    with open("input.txt", "r") as file:
        input_str = file.read()

    lights = create_light_map(input_str)

    while len(lights) > 1:
        to_prune = [
            light for light, connections in lights.items() if len(connections) != 4
        ]
        for prune in to_prune:
            lights.pop(prune)
            for connections in lights.values():
                connections.discard(prune)

    print(next(iter(lights.keys())))


if __name__ == "__main__":
    main()
