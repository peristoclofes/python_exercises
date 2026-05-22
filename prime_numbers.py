#Exercise 31. Print Alternate Prime Numbers
"""Practice Problem: Write a program to find all prime numbers up to 20, but only print every second (alternate)
prime number found.

Exercise Purpose: This exercise combines “Nested Loops” (to check for primality) with “Step Logic.” It requires
the programmer to first identify a subset of data and then apply a secondary filter, a common task in data reporting.

Given Input: Limit = 20

Expected Output: 2, 5, 11, 17"""
import math
n = 21

def primenumber(number):
    mathsqrt = int(math.sqrt(number)+1)
    if number <= 1: return False
    elif number <= 3: return True
    elif number%2 == 0: return False

    for i in range(3, mathsqrt, 2):
        if number%i == 0:
            return False
    return True

pn = primenumber(n)
print(f"Is {n} a prime number? - {pn}")

# iteration of the prime numbers
listprime = []

for i in range(n):
    if primenumber(i) == True:
        listprime.append(i)

print(listprime[::2])
