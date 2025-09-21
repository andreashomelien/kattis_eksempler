svar = input().split(" ")
ny_str = ""
for token in svar:
    for i in range(len(token)):
        if (len(token) > i+1) and (token[i] == token[i+1]):
            continue
        else:
            ny_str += token[i]
    ny_str += " "
print(ny_str)