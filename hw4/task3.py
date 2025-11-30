from task2 import gcd

def lcm(num1, num2):
    return (num1 * num2) // gcd(num1,num2)

while True:
    a = input('Enter first number: ')
    if not a.isdigit():
        print('Must be a number!')
        continue
    elif int(a) > 10000:
        print('Must not be over 10 000')
        continue

    a = int(a)

    b = input('Enter second number: ')
    if not b.isdigit():
        print('Must be a number!')
        continue
    elif int(b) > 10000:
        print('Must not be over 10 000')
        continue

    b = int(b)

    print(f'LCM of {a} and {b} is {lcm(a, b)}')
    break