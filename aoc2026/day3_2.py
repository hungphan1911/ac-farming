import sys
def run_code():
    inp = sys.stdin.read().split()
    grid = [int(''.join(['1' if c == '#' else '0' for c in line]), 2) for line in inp]
    m, n = len(grid), len(inp[0])

    ans = 0
    for dx in range(1, n):
        for dy in range(n - dx):
            s = dx + dy
            for y in range(m - s):
                ans += (grid[y+dx] & (grid[y] << dy) & (grid[y+dy] << s) & (grid[y+s] << dx)).bit_count()

    print(ans)

run_code()
