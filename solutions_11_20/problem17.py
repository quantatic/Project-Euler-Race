import time

# Observations:
# - 11-19 are edge cases
# - 1-9 are hard-coded length
# - 20-99 are 2nd digit length + first digit length (unique first digit)
# - 100-999 are 1-9 length + "hundred and" + 2-digit rules

KNOWN_LENGTHS = {
    1: 3,
    2: 3,
    3: 5,
    4: 4,
    5: 4,
    6: 3,
    7: 5,
    8: 5,
    9: 4,
    10: 3,
    11: 6,
    12: 6,
    13: 8,
    14: 8,
    15: 7,
    16: 7,
    17: 9,
    18: 8,
    19: 8,
    20: 6,
    30: 6,
    40: 5,
    50: 5,
    60: 5,
    70: 7,
    80: 6,
    90: 6,
    100: 10,
    200: 10,
    300: 12,
    400: 11,
    500: 11,
    600: 10,
    700: 12,
    800: 12,
    900: 11,
    1_000: 11,
}
HUNDRED_AND_LENGTH = 10


def num_chars_for_number(val: int) -> int:
    if val in KNOWN_LENGTHS:
        return KNOWN_LENGTHS[val]
    elif val < 100:
        return KNOWN_LENGTHS[val // 10 * 10] + KNOWN_LENGTHS[val % 10]
    else:
        return (
            KNOWN_LENGTHS[val // 100]
            + HUNDRED_AND_LENGTH
            + num_chars_for_number(val % 100)
        )


def solve() -> int:
    start = time.perf_counter()

    total_chars = 0
    for i in range(1, 1001):
        total_chars += num_chars_for_number(i)

    solution = total_chars
    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 21124
print(solution)
print(time_taken)
