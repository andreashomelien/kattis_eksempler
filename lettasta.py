ant_problemer = int(input())
ant_teams = int(input())

ordbok_på_problemer = {}
navn_på_problemer = input().split(" ")
for i in range(ant_problemer): 
    ordbok_på_problemer[navn_på_problemer[i]] = 0

for i in range(ant_teams): # legger til ant poeng i ordbok_på_problemer
    alle_poeng = input().split(" ")
    for j in range(ant_problemer):
        nøkkel = navn_på_problemer[j]
        ordbok_på_problemer[nøkkel] += int(alle_poeng[j])

# finner og skriver ut verdien med størst antall poeng
mest_poeng = 0
nøkkel_med_mest_poeng = ""
for nøkkel in ordbok_på_problemer.keys():
    if (ordbok_på_problemer.get(nøkkel) > mest_poeng):
        mest_poeng = ordbok_på_problemer.get(nøkkel) # henter verdien til nøkkelen
        nøkkel_med_mest_poeng = nøkkel

print(nøkkel_med_mest_poeng)
