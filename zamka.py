l = int(input())
d = int(input())
x = int(input())

for i in range(l, d + 1):
    teller = 0
    for tall in str(i):
        teller += int(tall)
    if (teller == x):
        print(i)
        break

maks_m = 0
for j in range(d + 1):
    teller = 0
    for tall in str(j):
        teller += int(tall)
    if (teller == x):
        maks_m = j

print(maks_m)
