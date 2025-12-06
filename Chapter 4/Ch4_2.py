def length(txt, idx=0):  
    if txt == "":         
        return 0
    ch = txt[0]          

    symbol = "*" if (idx % 2 == 0) else "~"
    print(ch + symbol, end="")  
    return 1 + length(txt[1:], idx + 1)  

print(" *** Length of string (Recursion) ***")
user_input = input("Enter Input : ")
result = length(user_input)  
print(f"\nlength of '{user_input}' is {result}")
