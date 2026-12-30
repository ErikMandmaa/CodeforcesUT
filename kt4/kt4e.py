import sys

def main():
    n = int(sys.stdin.read().split()[0])

    prod = 1
    x = n
    p = 2
    while p * p <= x:
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            prod *= 2 * e + 1
        p += 1 if p == 2 else 2
    if x > 1:
        prod *= 3

    print((prod + 1) // 2)

main()