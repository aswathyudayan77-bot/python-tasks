
word1 = input("enter word1 ")#ABCD
word2 = input("enter word2 ")#PQR

# word1=>ABCD
     # 01234
# word2=>PQRST

if len(word1) > len(word2):

    print(word1[len(word2):])

elif len(word2) > len(word1):

    print(word2[len(word1):])

    