S = input().strip().replace(" ", "")

res = 0
sign = 1
stack = [1]

i, n = 0, len(S)

while i < n:
    sym = S[i]
    if sym in '+-':
        cur = 1
        while i < n and S[i] in '+-':
            if S[i] == '-':
                cur = -cur
            i += 1
        sign = stack[-1] * cur
    elif sym == '(':
        stack.append(sign)
        i += 1
    elif sym == ')':
        stack.pop()
        i += 1
    elif sym.isdigit():
        num = 0
        while i < n and S[i].isdigit():
            num = num * 10 + int(S[i])
            i += 1
        res += sign * num
    else:
        i += 1

print(res)
