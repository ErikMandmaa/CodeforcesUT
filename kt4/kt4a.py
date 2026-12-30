import sys

def main():
    m = int(sys.stdin.read().split()[0])
    print("".join("1" if m % k == 0 else "0" for k in range(1, 13)))

main()
