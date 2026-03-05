lambda x: x * 2
def double(x): return x * 2


def even_or_odd(x):
    if x % 2 == 0:
        return "Even"
    else:
        return "Odd"


def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
