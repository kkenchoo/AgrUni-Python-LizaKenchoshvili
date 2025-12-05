import random
import math

def ab_pair(n):
    counter = 0

    for _ in range(n):
        a = random.random()
        b = random.random()

        if math.sqrt(a**2 + b**2) <= 1:
            counter += 1

    return 4 * counter/n

print(ab_pair(100000000))

'''
რაც უფრო ვზრდით არგუმენტს მით უფრო მეტად უახლოვდება პი-ის ნამდვილ მნიშვნელობას, 
კოდი აგენერირებს და ამოწმებს წერტილებს, რომლებიც მოხვდებიან ერთეულოვანი წრეწირის შიგნით
'''