# ROYGBVROYGBV


def main():
    with open("input.txt") as f:
        input = f.read().strip().lower()

    waypoints = "roygbv"
    curr_pos = 0
    total_distance = 0

    for letter in input:
        target_pos = waypoints.index(letter)
        steps = (target_pos - curr_pos) % len(waypoints)
        total_distance += steps or len(waypoints)
        curr_pos = target_pos

    print(f"Total distance: {total_distance}")


if __name__ == "__main__":
    main()
