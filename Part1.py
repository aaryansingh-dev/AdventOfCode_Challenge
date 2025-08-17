def countSafe(input):
    # need to first determine if the report is increasing or decreasing
    # then check if it is safe or unsafe

    count = 0
    for report in input:
        if len(report) < 2:
            count += 1
            continue
        if report[0] < report[1]:
            count += isIncreasingSafe(report, 3)
        elif report[0] > report[1]:
            count += isDecreasingSafe(report, 3)

    return count


def isIncreasingSafe(report, maxLimit):
    for ind in range(1, len(report)):
        if report[ind] <= report[ind - 1] or (report[ind] - report[ind - 1]) > maxLimit:
            return 0
    return 1


def isDecreasingSafe(report, maxLimit):
    for ind in range(1, len(report)):
        if report[ind] >= report[ind - 1] or (report[ind - 1] - report[ind]) > maxLimit:
            return 0
    return 1


def readFile(path):
    rows = []
    with open("input.txt") as f:
        for line in f:  # loops through every line in the file
            row = line.split()  # split by spaces
            finalRow = [int(num) for num in row]  # convert each to int
            rows.append(finalRow)

    return rows


def main():
    data = readFile(r'input.txt')
    val = countSafe(data)

    print(val)


if __name__ == "__main__":
    main()
