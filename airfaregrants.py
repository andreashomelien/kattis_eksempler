ledige_fly = int(input())

første_pris = int(input())
maks_pris_fly = første_pris
min_pris_fly = første_pris

for i in range(ledige_fly - 1):
    pris = int(input())
    if (pris > maks_pris_fly):
        maks_pris_fly = pris
    elif (pris < min_pris_fly):
        min_pris_fly = pris

svar = min_pris_fly - min((maks_pris_fly / 2), min_pris_fly)
print(int (svar))