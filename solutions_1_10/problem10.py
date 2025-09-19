# TODO: More efficient sieve?

import time
import math

start = time.perf_counter()

PRIMES_BELOW = 2_000_000

# ignore even numbers
sieve = [True] * PRIMES_BELOW

for i in range(3, math.isqrt(PRIMES_BELOW), 2):
    if sieve[i]:
        for j in range(i ** 2, PRIMES_BELOW, i * 2):
            sieve[j] = False

primes_sum = 2 + sum(i for i in range(3, PRIMES_BELOW, 2) if sieve[i])

end = time.perf_counter()

print(primes_sum)

print((end - start))
