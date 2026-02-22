text = 'python is great and python is easy to learn python'
dict = {}
words = text.lower().split()
for word in words:
    if word in dict:
        dict[word] += 1
    else:
        dict[word] = 1
print(dict)
    