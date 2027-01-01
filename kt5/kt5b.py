import sys

def main():
    m, n, t = map(int, sys.stdin.read().split()[:3])

    best_idle = None
    best_count = 0

    max_a = t // m if m > 0 else 0
    for a in range(max_a + 1):
        remaining = t - a * m
        b = remaining // n if n > 0 else 0
        idle = remaining - b * n
        count = a + b
        if best_idle is None or idle < best_idle or (idle == best_idle and count > best_count):
            best_idle = idle
            best_count = count

    print(best_count)

main()