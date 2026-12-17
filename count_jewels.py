J = input()
S = input()

k=0
for letter in S:
    if letter in J:
        k += 1

print(k)