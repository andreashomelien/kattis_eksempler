import random, string
svar = input()
random_char = random.choice(string.ascii_letters + string.digits)

fortsett = True
while fortsett:
    if (random_char != svar):
        print(random_char)
        fortsett = False
    else:
        random_char += random.choice(string.ascii_letters + string.digits)
        