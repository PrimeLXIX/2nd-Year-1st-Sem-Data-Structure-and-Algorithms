sentence = input("Enter words: ").split(" ")
for i in range(len(sentence)):
    print(sentence.pop(),end=" ")