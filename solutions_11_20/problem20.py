import time
import math


def solve() -> int:
    start = time.perf_counter()

    product = math.prod(range(1, 101))
    solution = sum(map(int, str(product)))

    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 648
print(solution)
print(time_taken)
