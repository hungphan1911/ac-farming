from bisect import bisect_left
import bisect

q = int(input())
s = input()
t = input()

n, m = len(s), len(t)
b = [0] * n
for i in range(n):
    b[i] = ''.join(s[i:min(n, i+m)]) == t

has_substr = []
for i in range(n):
    if b[i]:
        has_substr.append(i)
for _ in range(q):
    l, r = map(int, input().split())
    l -= 1
    r -= 1
    first = bisect_left(has_substr, l)
    if first >= len(has_substr):
        print('No')
        continue
    li = has_substr[first]
    ri = li + m - 1
    if l <= li <= ri <= r:
        print('Yes')
    else:
        print('No')
