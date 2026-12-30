import sys

def main():
    line = sys.stdin.readline()
    while line and not line.strip():
        line = sys.stdin.readline()
    n = int(line.split()[0])
    lim = max(10, int(n ** (2.0 / 3.0)) + 1)
    lim = min(lim, n) if n > 10 else 10
    mu = [1] * (lim + 1)
    is_comp = [False] * (lim + 1)
    primes = []
    mu[0] = 0
    for i in range(2, lim + 1):
        if not is_comp[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            ip = i * p
            if ip > lim:
                break
            is_comp[ip] = True
            if i % p == 0:
                mu[ip] = 0
                break
            mu[ip] = -mu[i]

    small = [0] * (lim + 1)
    s = 0
    for i in range(1, lim + 1):
        s += mu[i]
        small[i] = s

    memo = {}

    def mertens(x):
        if x <= lim:
            return small[x]
        if x in memo:
            return memo[x]
        res = 1
        d = 2
        while d <= x:
            q = x // d
            d2 = x // q
            res -= (d2 - d + 1) * mertens(q)
            d = d2 + 1
        memo[x] = res
        return res

    sys.stdout.write(str(mertens(n)) + "\n")

main()