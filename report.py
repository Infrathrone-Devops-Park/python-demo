"""Two identical functions -> SonarQube duplication detection (S4144/CPD)."""


def summarize_sales(rows):
    total = 0
    count = 0
    biggest = 0
    smallest = 0
    for r in rows:
        total += r
        count += 1
        if r > biggest:
            biggest = r
        if r < smallest:
            smallest = r
    average = total / count if count else 0
    spread = biggest - smallest
    print("total:", total)
    print("count:", count)
    print("biggest:", biggest)
    print("smallest:", smallest)
    print("average:", average)
    print("spread:", spread)
    return total, count, biggest, smallest, average, spread


def summarize_costs(rows):
    total = 0
    count = 0
    biggest = 0
    smallest = 0
    for r in rows:
        total += r
        count += 1
        if r > biggest:
            biggest = r
        if r < smallest:
            smallest = r
    average = total / count if count else 0
    spread = biggest - smallest
    print("total:", total)
    print("count:", count)
    print("biggest:", biggest)
    print("smallest:", smallest)
    print("average:", average)
    print("spread:", spread)
    return total, count, biggest, smallest, average, spread
