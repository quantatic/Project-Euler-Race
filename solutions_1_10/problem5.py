import math
import time

start = time.perf_counter()

solution = math.lcm(*range(1, 20))

end = time.perf_counter()

print(solution)

print((end - start))
