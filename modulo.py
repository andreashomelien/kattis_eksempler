liste_set = set()
sum = 0
for i in range(10):
    tall = int(input())
    svar = tall % 42
    if (svar not in liste_set):
        liste_set.add(svar)
        sum += 1
    
print(sum)