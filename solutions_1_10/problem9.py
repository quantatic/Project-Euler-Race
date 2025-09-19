# TODO: Closed form solution for triplet

import time

start = time.perf_counter()

WANTED_SUM = 1_000

squares_map = {i: (i ** 2) for i in range(1, WANTED_SUM)}


def get_triplet(sum: int):
    for a in range(1, sum):
        a_squared = squares_map[a]

        b_range = range(a, sum - a)
        c_range = range(sum - (2 * a), a, -1)

        for b, c in zip(b_range, c_range):
            if a_squared + squares_map[b] == squares_map[c]:
                return a, b, c


a, b, c = get_triplet(WANTED_SUM)

end = time.perf_counter()

print(a * b * c)

print((end - start))
