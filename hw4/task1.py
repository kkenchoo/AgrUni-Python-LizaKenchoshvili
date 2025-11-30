def prime_or_comp(num):

    if num == 1:
        return 'Neither Prime Nor Composite'

    num_root = int(num ** 0.5)

    for i in range(2,num_root + 1):
        if num % i == 0:
            return False

    return True

print(prime_or_comp(11))
print(prime_or_comp(200))
print(prime_or_comp(3))

