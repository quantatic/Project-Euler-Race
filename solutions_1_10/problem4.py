import time

start = time.time()


def is_palindrome(num: int) -> bool:
    digits = []
    while num:
        digits.append(num % 10)
        num //= 10

    return digits == digits[::-1]


largest_palindrome = 0
for i in reversed(range(100, 1_000)):
    for j in reversed(range(i, 1_000)):
        test_number = i * j

        if test_number <= largest_palindrome:
            break

        if is_palindrome(test_number):
            largest_palindrome = test_number

end = time.time()

print(largest_palindrome)

print((end - start))
