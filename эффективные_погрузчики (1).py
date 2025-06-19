n = int(input())
s = list(map(int, input().split()))

r1 = [0] * n
l = 0
r = -1
for i in range(n):
    if i > r:
        k = 1
    else:
        candidate = r1[l + r - i]
        limit = r - i + 1
        if candidate < limit:
            k = candidate
        else:
            k = limit

    while i - k >= 0 and i + k < n and s[i - k] == s[i + k]:
        k += 1
    r1[i] = k

    if i + k - 1 > r:
        l = i - k + 1
        r = i + k - 1

r2 = [0] * n
l = 0
r = -1
for i in range(n):
    if i > r:
        k = 0
    else:
        candidate = r2[l + r - i + 1]
        limit = r - i + 1
        if candidate < limit:
            k = candidate
        else:
            k = limit

    while i - k - 1 >= 0 and i + k < n and s[i - k - 1] == s[i + k]:
        k += 1
    r2[i] = k

    if i + k - 1 > r:
        l = i - k
        r = i + k - 1

max_route = 0
for i in range(n):
    odd_route = 2 * r1[i] - 1
    even_route = 2 * r2[i]

    if odd_route >= 2:
        if odd_route > max_route:
            max_route = odd_route

    if even_route >= 2:
        if even_route > max_route:
            max_route = even_route

if max_route >= 2:
    print(max_route)
else:
    print(0)
