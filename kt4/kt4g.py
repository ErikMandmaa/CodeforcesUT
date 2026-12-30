import sys
from math import gcd

def main():
    a, c = map(int, sys.stdin.read().split()[:2])

    if c % a != 0:
        print(-1)
        return

    b = c // a
    g = gcd(a, b)
    while g != 1:
        b *= g
        a //= g
        g = gcd(a, b)

    print(b)

main()