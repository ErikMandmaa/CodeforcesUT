import sys

def main():
    n = int(sys.stdin.read().split()[0])

    twos = 0
    fives = 0
    prod = 1
    for i in range(2, n + 1):
        x = i
        while x % 2 == 0:
            x //= 2
            twos += 1
        while x % 5 == 0:
            x //= 5
            fives += 1
        prod = prod * x % 10

    prod = prod * pow(2, twos - fives, 10) % 10
    print(prod)

main()