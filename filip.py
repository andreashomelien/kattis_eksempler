svar = input().split()
a, b = svar[0][::-1], svar[1][::-1] # reverserer setningen str
a, b = int(a), int(b) # gjør om til int

if (a > b):
    print(a)
elif (a < b):
    print(b)
