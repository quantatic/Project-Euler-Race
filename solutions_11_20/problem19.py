import time


def solve() -> int:
    start = time.perf_counter()

    KNOWN_DAYS = {
        1: 31,
        3: 31,
        4: 30,
        5: 31,
        6: 30,
        7: 31,
        8: 31,
        9: 30,
        10: 31,
        11: 30,
        12: 31,
    }

    year = 1901
    month = 1

    # 0 == Monday, 6 == Sunday, etc.
    day = 1

    first_sundays = 0

    for year in range(1901, 2001):
        for month in range(1, 13):
            if day == 6:
                first_sundays += 1

            month_days = KNOWN_DAYS.get(month)
            if month_days is None:
                if year % 4 == 0:
                    month_days = 29
                else:
                    month_days = 28

            day = (day + month_days) % 7

    solution = first_sundays
    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 171
print(solution)
print(time_taken)
