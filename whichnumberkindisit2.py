import math

ant_linjer = int(input())

for i in range(ant_linjer):
    tall = int(input())

    is_odd = False
    is_perfect_square = False

    if (tall % 2 != 0): # is odd
        is_odd = True

    if (math.sqrt(tall) % 1 == 0):
        is_perfect_square = True

    if (is_odd == True and is_perfect_square == True):
        print("OS")
    elif (is_odd == True and is_perfect_square == False):
        print("O")
    elif (is_odd == False and is_perfect_square == True):
        print("S")
    else:
        print("EMPTY")
