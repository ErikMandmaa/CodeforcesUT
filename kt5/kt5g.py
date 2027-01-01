import sys
from math import comb

def main():
    k, n = map(int, sys.stdin.read().split()[:2])
    print(comb(n + k - 1, k - 1) % (10**9 + 7))

main()