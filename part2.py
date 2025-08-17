def isSafe(report):
    # first we cannot decide which is the right direction
    # also we need to remove any one element
    # find the first violation and then remove that or the element behind it

    # assuming that the number
    if len(report) < 2:
        return True, -1

    direction = None
    for ind in range(1, len(report)):
        diff = report[ind] - report[ind-1]
        if diff == 0:
            return False, ind
        if abs(diff) > 3:
            return False, ind
        if not direction:
            direction = 1 if diff > 0 else -1
        if (direction == 1 and diff < 0) or (direction == -1 and diff > 0):
            return False, ind

    return True, -1


def checkAll(data):
    count = 0

    for report in data:
        isReportSafe, ind = isSafe(report)
        count += isReportSafe

        if not isReportSafe and ind >= 0:
            isReportSafe, _ = isSafe(report[:ind] + report[ind+1:])
            if isReportSafe:
                count += 1
                continue

        if not isReportSafe and ind > 0:
            isReportSafe, _ = isSafe(report[:ind-1] + report[ind:])
            if isReportSafe:
                count += 1
                continue

        if not isReportSafe and ind > 1:
            isReportSafe, _ = isSafe(report[:ind-2] + report[ind-1:])
            if isReportSafe:
                count += 1
                continue

    return count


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
    val = checkAll(data)

    print(val)


if __name__ == "__main__":
    main()