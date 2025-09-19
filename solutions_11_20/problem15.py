import time
import math

# Number of ways to go either right or down, but have exactly 20 rights (and 20 downs) by the end.
#
# Alternatively, 40 choose 20

# -> Tuple[int, float]
def solve():
    start = time.perf_counter()

    SIDE_LENGTH = 20

    solution = math.factorial(SIDE_LENGTH * 2) // (math.factorial(SIDE_LENGTH) ** 2)

    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 137846528820
print(solution)
print(time_taken)
