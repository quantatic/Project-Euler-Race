import time

start = time.perf_counter()

fib = 1
fib_last = 1
total = 0
while fib <= 4_000_000:
    fib, fib_last = fib + fib_last, fib

    if fib % 2 == 0:
        total += fib

end = time.perf_counter()

print(total)

print((end - start))
