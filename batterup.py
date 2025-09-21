N = int(input())
svar = input().split()

total, ant = 0, 0
for i in range(N):
    tall = int(svar[i])
    if tall >= 0:
        total += tall
        ant += 1

print(total / ant)
