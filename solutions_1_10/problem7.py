# TODO: Improve

import time
import math

start = time.perf_counter()


def nth_prime(n: int):
    prime_upper_bound = int(n * (math.log(n) + math.log(math.log(n)) - 0.5))

    # ignore even numbers
    sieve = [True] * prime_upper_bound

    for i in range(3, math.isqrt(prime_upper_bound), 2):
        if sieve[i]:
            for j in range(i ** 2, prime_upper_bound, i * 2):
                sieve[j] = False

    num_found = 1
    for i in range(3, prime_upper_bound, 2):
        if sieve[i]:
            num_found += 1

            if num_found == n:
                return i

    raise Exception()


NTH_PRIME = 10_001

result = nth_prime(NTH_PRIME)

end = time.perf_counter()

print(result)

print((end - start))
