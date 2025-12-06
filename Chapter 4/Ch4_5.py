def staircase(n, step=1):
    if n == 0:
        return "Not Draw!"
    if n > 0: 
        if step > n:
            return ""
        return "_" * (n - step) + "#" * step + "\n" + staircase(n, step + 1)
    else:  
        n = abs(n)
        if step > n:
            return ""
        return "_" * (step - 1) + "#" * (n - step + 1) + "\n" + staircase(-n, step + 1)

print(" *** Stair case ***")
print(staircase(int(input("Enter Input : "))).rstrip())
print("===== End of program =====")
