import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    arvud = list(map(int, data[1:1 + n]))

    parim = 0
    jooksev = 0
    for x in arvud:
        jooksev = max(0, jooksev + x)
        parim = max(parim, jooksev)

    print(parim)

main()
