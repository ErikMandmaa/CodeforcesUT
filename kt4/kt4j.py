import sys

def main():
    line = sys.stdin.readline()
    while line and not line.strip():
        line = sys.stdin.readline()

    r = 0
    for ch in line:
        if ch == "0" or ch == "1":
            r = (r * 2 + (ch == "1")) % 131071

    sys.stdout.write("1\n" if r == 0 else "0\n")

main()