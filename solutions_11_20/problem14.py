import time


def solve():
    start = time.perf_counter()

    biggest_chain_length = 0
    biggest_chain_value = 0

    MAXIMUM_CHECK_VALUE = 1_000_000
    collatz_cache = [0] * MAXIMUM_CHECK_VALUE

    for val in range(1, MAXIMUM_CHECK_VALUE):
        length = 0

        original_val = val
        checkpoints = []

        while val != 1:
            if val < MAXIMUM_CHECK_VALUE:
                if cached_len := collatz_cache[val]:
                    length += cached_len
                    break

                checkpoints.append((val, length))

            if not val & 1:
                val >>= 1
                length += 1
            else:
                val = ((val * 3) + 1) // 2
                length += 2

        for v, l in checkpoints:
            collatz_cache[v] = length - l

        collatz_cache[original_val] = length

        if length > biggest_chain_length:
            biggest_chain_length = length
            biggest_chain_value = original_val

    solution = biggest_chain_value
    end = time.perf_counter()

    return (solution, end - start)


(solution, time_taken) = solve()

assert solution == 837799
print(solution)
print(time_taken)
