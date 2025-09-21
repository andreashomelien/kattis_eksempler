ant_linjer = input().split(" ")

sum1 = 0
sum2 = 0
for i in range(2):
    alle_tall = input().split(" ")
    for tall in alle_tall:
        if i == 0:
            sum1 += int(tall)
        else:
            sum2 += int(tall)

if (sum1 == sum2):
    print("Oh no")
elif (sum1 > sum2):
    print("Button 1")
else:
    print("Button 2")