import math


def get_player_pos() -> tuple[float, float, float]:
    while True:
        value = input("Enter new coordinates as floats in format "
                      "'x,y,z': ").split(",")
        try:
            x, y, z = value
        except ValueError:
            print("Invalid syntax")
            continue

        i = 0
        coordinates = []
        for temp in [x, y, z]:
            try:
                coordinates.append(float(temp))
                i += 1
            except ValueError as e:
                print(f"Error on parameter '{temp}': {e}")
                coordinates = []
                break
            if i != 3:
                continue
        return (coordinates[0], coordinates[1], coordinates[2])


def message(pos1: tuple[float, float, float]) -> None:
    print(f"Got a first tuple: ({pos1[0]}, {pos1[1]}, "
          f"{pos1[2]})")
    print(f"It includes: X={pos1[0]}, Y={pos1[1]}, "
          f"Z={pos1[2]}")
    distance_center = math.sqrt(pos1[0]**2 + pos1[1]**2
                                + pos1[2]**2)
    print(f"Distance to center: {round(distance_center, 4)}\n")


def calc_distance(pos1: tuple[float, float, float],
                  pos2: tuple[float, float, float]) -> None:
    distance = math.sqrt((pos2[0]-pos1[0])**2 +
                         (pos2[1]-pos1[1])**2 + (pos2[2]-pos1[2])**2)
    print(f"Distance between the 2 sets of coordinates: {round(distance, 4)}")


if __name__ == "__main__":
    print("=== Game Coordinate System ===\n")
    print("Get a first set of coordinates")
    pos1 = get_player_pos()
    message(pos1)
    print("Get a second set of coordinates")
    pos2 = get_player_pos()
    calc_distance(pos1, pos2)
