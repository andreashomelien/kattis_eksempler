svar = input().split(" ")

n = int(svar[0])
m = int(svar[1])

liste_mandag = []
liste_torsdag = []

svar1 = input().split(" ")
for i in range(n):
    liste_mandag.append(svar1[i])

svar2 = input().split(" ")
for k in range(m):
    liste_torsdag.append(svar2[k])

alle_tall = ""
for tall in liste_mandag:
    if tall in liste_torsdag:
        alle_tall += tall + " "
    
print(alle_tall)