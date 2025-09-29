# word_count.py

def count_words(filename):
    f = open(filename, "r")
    data = f.read()
    f.close()
    words = data.split(" ")
    d = {}
    for w in words:
        if w in d:
            d[w] = d[w] + 1
        else:
            d[w] = 1
    for k in d.keys():
        print(k, d[k])

count_words("sample.txt")
