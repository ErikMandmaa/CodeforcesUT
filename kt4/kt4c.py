import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    nums = list(map(int, data[1:1 + n]))
    limit = max(nums)

    sieve = bytearray([1]) * (limit + 1)
    sieve[0] = sieve[1] = 0
    i = 2
    while i * i <= limit:
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(range(i * i, limit + 1, i)))
        i += 1

    primes = [p for p in range(2, limit + 1) if sieve[p]]

    out = []
    for x in nums:
        for p in primes:
            if sieve[x - p]:
                out.append(f"{p} {x - p}")
                break

    sys.stdout.write("\n".join(out) + "\n")

main()