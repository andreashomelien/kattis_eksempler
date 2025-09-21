svar = input().split(" ")
num_articles, impact_factor = int(svar[0]), int(svar[1])
print((num_articles * (impact_factor - 1)) + 1)
