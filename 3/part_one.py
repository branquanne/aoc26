def main():
    with open("map.txt") as f:
        input = [line.rstrip("\n") for line in f]

    height = len(input)
    width = len(input[0])

    num_squares = 0
    for top in range(0, height):
        for left in range(0, width):
            if input[top][left] != "#":
                continue

            for side in range(1, min(height - top, width - left)):
                if (
                    (input[top][left + side] == "#")
                    and input[top + side][left] == "#"
                    and input[top + side][left + side] == "#"
                ):
                    num_squares += 1

    print(num_squares)


if __name__ == "__main__":
    main()
