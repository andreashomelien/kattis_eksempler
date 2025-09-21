svar = input().split(" ")
rad = int(svar[0])
kolonne = int(svar[1])

slutt_ord = ""

for i in range(rad):
    streng = input()
    for j in range(kolonne):
        if (streng[j] != "."):
            slutt_ord += streng[j]

print(slutt_ord)
