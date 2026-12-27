"""Integer coarea certificate. Run with Python 3.9 or later."""
from math import isqrt


def bound(n):
    if n < 2 or n % 2:
        raise ValueError("use a positive even grid size")
    # Variables are t and x in the proof. m >= h/n^2.
    scale = 10**8
    loss = 0
    for i in range(n // 2):
        a = n - i - 1
        worst = 0
        for j in range(n):
            h = isqrt(a*a*n*n + (n*n - a*a)*j*j)
            # Round up an upper bound on the loss factor times scale.
            num = (2*n - i)*(j + 1)*(n - j)*(n*(h + a*n) + (j + 1)*(h + n*n))
            den = h*(n*n + h)*(h + a*n)
            worst = max(worst, (num*scale + den - 1)//den)
        loss += worst*((i + 1)**3 - i**3)
    den = 3*n**3*scale
    num = den - 4*loss
    print("Area lower bound rounded down in millionths:", (10**6*num)//den)
    if 125*num <= 114*den:
        raise ValueError("insufficient precision")


if __name__ == "__main__":
    bound(1024)
