word1 = input(" ")
word2 = input(" ")

letter_word1 = []
for a in word1:
    for b in a:
        letter_word1.append(b)

letter_word2 = []
for c in word2:
    for d in c:
        letter_word2.append(d)

letters = []
for e in letter_word1:

    if e in letters:
       continue

    else:
        if e in letter_word2:
            letters.append(e)

letters = (sorted(sorted(letters), key=str.lower))

print("".join(letters))