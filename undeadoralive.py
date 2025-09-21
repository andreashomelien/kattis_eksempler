import re
liste = re.findall(r":\)|:\(", input())
uten_duplikater = set(liste)
if (":)" in uten_duplikater) and (":(" in uten_duplikater):
    print("double agent")
elif (":)" in uten_duplikater):
    print("alive")
elif (":(" in uten_duplikater):
    print("undead")
else:
    print("machine")