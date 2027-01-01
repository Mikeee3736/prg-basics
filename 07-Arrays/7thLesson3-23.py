variable= "An apple a day keeps a doctor away"
words=1
for i in variable:
    if i==" ":
        words=words+1

if variable==""or variable==" ":
    words=0
print("Text: ",variable)
print("Number of words: ", words)
