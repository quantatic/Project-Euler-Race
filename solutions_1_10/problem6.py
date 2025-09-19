import time

start = time.perf_counter()

sum_squares = sum(i ** 2 for i in range(1, 101))
square_sum = sum(range(1, 101)) ** 2

end = time.perf_counter()

print(square_sum - sum_squares)

print((end - start))
