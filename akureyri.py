ordbok = {}

antLinjer = int(input())

for i in range(antLinjer):
    navn = input()
    lokasjon = input()

    if (lokasjon not in ordbok):
        ordbok[lokasjon] = 1
    else:
        ordbok[lokasjon] += 1

for nøkkel in ordbok.keys():
    print(f"{nøkkel} {ordbok.get(nøkkel)}")
