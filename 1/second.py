from collections import Counter


def get_least_common(input: list):
    min = Counter(input)
    return min.most_common()[-1][0]


def remove_least_common(input: list, least_common: int):
    return [i for i in input if i != least_common]


def main():
    input = []

    with open("input.txt") as f:
        for line in f:
            input.append(int(line))

    f.close()

    least_common = get_least_common(input)

    i1 = remove_least_common(input, least_common)

    second_least_common = get_least_common(i1)

    i2 = remove_least_common(i1, second_least_common)

    third_least_common = get_least_common(i2)

    print(least_common * second_least_common * third_least_common)


if __name__ == "__main__":
    main()
