navn = "UAPC"
like = set(input()) ^ set(navn)

res = ""
for bokstav in navn:
    if bokstav in like:
        res += bokstav
print(res)
