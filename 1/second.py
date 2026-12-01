from collections import Counter


def get_least_common(input: list):
    min = Counter(input)
    return min.most_common()[-3:]


def main():
    input = []

    with open("input.txt") as f:
        for line in f:
            input.append(int(line))

    f.close()

    min: list = get_least_common(input)

    print(min[0][0] * min[1][0] * min[2][0])


if __name__ == "__main__":
    main()
