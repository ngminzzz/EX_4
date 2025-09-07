# 1.Write a Python function to find the maximum of three numbers.
import math


def max_of_three(a, b, c):
    return max(a, b, c)
print(max_of_three(10, 25, 15))


# 2.Write a Python function to sum all the numbers in a list.

def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
print(sum_list([1, 2, 3, 4, 5]))

# 3.Write a Python program to reverse a string.

def reverse_string(s):
    return s[::-1]
print(reverse_string("Python"))


# 4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.

def factorial(n):
    if n < 0:
        return
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print(factorial(5))


# 5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
import math
def is_prime(n):
    if n < 1:
        return False
    elif n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True
if __name__ == '__main__':
    n=int(input("nhap mot so: "))
    if is_prime(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is not a prime number.")



# 6.Write a Python function to print
# 1.all prime numbers that less than a number (enter prompt keyboard).
# 2.the first N prime numbers

import math
def is_prime(n):
    if n < 1:
        return False
    elif n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True
def primes_less_than_n():
    n = int(input("Nhập một số nguyên dương n: "))
    primes = [i for i in range(2, n) if is_prime(i)]
    print(f"Các số nguyên tố nhỏ hơn {n}: {primes}")

def first_n_primes():
    N = int(input("Nhập số lượng N số nguyên tố đầu tiên: "))
    primes, num = [], 2
    while len(primes) < N:
        if is_prime(num):
            primes.append(num)
        num += 1
    print(f"{N} số nguyên tố đầu tiên: {primes}")
if __name__ == "__main__":
    primes_less_than_n()
    first_n_primes()


# 7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.

def is_perfect(n):
    if n < 2:
        return False
    divisors_sum = 1
    for i in range(2,n):
        if n % i == 0:
            divisors_sum += i
    return divisors_sum == n
print(is_perfect(12))
print(is_perfect(2))

# 8.Write a Python function to check whether a string is a pangram or not.

def is_pangram(s):
    s = s.lower()
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for char in alphabet:
        if char not in s:
            return False

    return True
print(is_pangram("The quick brown fox jumps over the lazy dog")) 