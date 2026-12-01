from collections import Counter


def get_most_common(input: list):
    max = Counter(input)
    return max.most_common(1)[0][0]


def remove_most_common(input: list, most_common: int):
    return [i for i in input if i != most_common]


def main():
    input = []

    with open("input.txt") as f:
        for line in f:
            input.append(int(line))

    f.close()

    most_common = get_most_common(input)
    i1 = remove_most_common(input, most_common)
    second_most_common = get_most_common(i1)
    i2 = remove_most_common(i1, second_most_common)
    third_most_common = get_most_common(i2)

    print(most_common * second_most_common * third_most_common)


if __name__ == "__main__":
    main()
