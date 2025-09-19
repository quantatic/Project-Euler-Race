import time
import math

start = time.perf_counter()

to_factor = 600851475143

# Search for factors of two first, so that we can increment by 2 at a time
while to_factor % 2 == 0:
    to_factor //= 2

current_factor = 3

while current_factor < math.isqrt(to_factor) + 1:
    if to_factor % current_factor == 0:
        to_factor //= current_factor
    else:
        current_factor += 2

end = time.perf_counter()

print(to_factor)

print((end - start))
