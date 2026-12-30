import sys

def ext_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y

def main():
    data = list(map(int, sys.stdin.read().split()))
    n = data[0]
    c1, n1 = data[1], data[2]
    c2, n2 = data[3], data[4]

    g, x0, y0 = ext_gcd(n1, n2)
    if n % g != 0:
        print(-1)
        return

    x0 *= n // g
    y0 *= n // g
    dx = n2 // g 
    dy = n1 // g  

    k_min = -((x0) // dx)
    k_max = y0 // dy

    if k_min > k_max:
        print(-1)
        return

    if c1 * dx - c2 * dy < 0:
        k = k_max
    else:
        k = k_min

    print(x0 + k * dx, y0 - k * dy)

main()