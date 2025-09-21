ant_linjer = int(input())

for i in range(ant_linjer):
    alle_tall = input().split(" ")

    teller = 0 # ant skilpadde invandrere teller
    for i in range(len(alle_tall) - 2):
        ant_skilpadder = int(alle_tall[i]) * 2
        if (int(alle_tall[i+1]) > ant_skilpadder):
            teller += int(alle_tall[i+1]) - ant_skilpadder

    if (teller < 0):
        print("0")
    else:
        print(teller)
