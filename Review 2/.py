words = ["level", "hello", "racecar", "world", "madam"]
for word in words:
    if word == word[::-1]:
        print(f"{word} is a palindrome")
