import time

start = time.perf_counter()

total = 0
for i in range(3, 1000, 3):
    total += i

for i in range(5, 1000, 5):
    if i % 3 != 0:
        total += i

end = time.perf_counter()

print(total)

print((end - start))
