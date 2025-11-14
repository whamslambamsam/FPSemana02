phrase = input(" ")
dic = {}

phrase = phrase.split(" ")
for x in phrase:
    dic[x] = len(x)

print(dic)