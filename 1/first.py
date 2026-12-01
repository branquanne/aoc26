from collections import Counter


def get_most_common(input: list):
    max = Counter(input)
    return max.most_common(3)


def main():
    input = []

    with open("input.txt") as f:
        for line in f:
            input.append(int(line))

    f.close()

    max = get_most_common(input)

    print(max[0][0] * max[1][0] * max[2][0])


if __name__ == "__main__":
    main()
