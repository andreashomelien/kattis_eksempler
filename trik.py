svar = input() # starter på venstre kopp

ball_på_plass = 1
for bokstav in svar:
    if (bokstav == "A" and ball_på_plass == 1):
        ball_på_plass = 2
    elif (bokstav == "A" and ball_på_plass == 2):
        ball_på_plass = 1

    elif (bokstav == "B" and ball_på_plass == 2):
        ball_på_plass = 3
    elif (bokstav == "B" and ball_på_plass == 3):
        ball_på_plass = 2

    elif (bokstav == "C" and ball_på_plass == 1):
        ball_på_plass = 3
    elif (bokstav == "C" and ball_på_plass == 3):
        ball_på_plass = 1

print(ball_på_plass)