import time
import math
import itertools


def solve():
    start = time.perf_counter()

    FACTORS_CACHE = {}

    def num_factors(to_factor: int):
        if (cached_factors := FACTORS_CACHE.get(to_factor)) is not None:
            return cached_factors

        count = 1
        original_to_factor = to_factor

        # Check divisibility by 2 first, to let us skip by 2 later
        this_count = 0
        while not to_factor % 2:
            to_factor //= 2
            this_count += 1

        count *= this_count + 1

        n = 3
        this_count = 0

        # Upper bound `n`, while still handling the case where the final value to factor out is exactly `n`
        while n <= math.isqrt(to_factor) or n == to_factor:
            if not to_factor % n:
                to_factor //= n
                this_count += 1
            else:
                count *= this_count + 1
                this_count = 0
                n += 2

        # Whatever count we've accumulated so far (for `n`, at this point), use it.
        count *= this_count + 1

        # If we have some unfactored value left over, it must be the final prime factor.
        if to_factor != 1:
            count *= 2

        FACTORS_CACHE[original_to_factor] = count
        return count

    WANTED_FACTORS = 501
    n = 1

    for n in itertools.count(start=2, step=1):
        n_plus_one = n + 1
        if not n % 2:
            triangle_factors = num_factors(n // 2) * num_factors(n_plus_one)
        else:
            triangle_factors = num_factors(n) * num_factors(n_plus_one // 2)

        if triangle_factors >= WANTED_FACTORS:
            break

    solution = (n * (n + 1)) // 2
    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 76576500
print(solution)
print(time_taken)
