import time


def solve() -> int:
    start = time.perf_counter()

    exponentiated_number = 2 ** 1000
    solution = sum(map(int, str(exponentiated_number)))
    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 1366
print(solution)
print(time_taken)
