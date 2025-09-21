svar = input().split(" ")
nr_hands = int(svar[0])
dominat_suit = svar[1]

dominant = {"A": 11, "K": 4, "Q": 3, "J": 20, "T": 10, "9": 14, "8": 0, "7": 0} 
not_dominant = {"A": 11, "K": 4, "Q": 3, "J": 2, "T": 10, "9": 0, "8": 0, "7": 0} 

sum = 0
for i in range(nr_hands * 4):
    inn = input()
    kort_nr = inn[0]
    suit = inn[1]
  
    if (suit == dominat_suit):
        sum += dominant[kort_nr]
    else:
        sum += not_dominant[kort_nr]

print(sum)