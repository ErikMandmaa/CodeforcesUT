import sys

def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    nums = list(map(int, data[1:1 + 3 * n]))

    blocks = []
    for i in range(n):
        x, y, z = sorted(nums[3 * i:3 * i + 3])
        blocks.append((y, z, x))  
        blocks.append((x, z, y)) 
        blocks.append((x, y, z))  

    blocks.sort(reverse=True)

    k = len(blocks)
    best = [0] * k
    for i in range(k):
        a, b, h = blocks[i]
        best[i] = h
        for j in range(i):
            if blocks[j][0] > a and blocks[j][1] > b:
                if best[j] + h > best[i]:
                    best[i] = best[j] + h

    print(max(best) if best else 0)

main()