import math
ant_linjer = int(input())

for i in range(ant_linjer):
    tall = int(input())
    skriv_ut_verdi = math.factorial(tall)
    print(str(skriv_ut_verdi)[-1])
