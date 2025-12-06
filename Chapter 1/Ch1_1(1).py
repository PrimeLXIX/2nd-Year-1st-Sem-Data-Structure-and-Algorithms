def Matching(s):
    stack = []
    unmatched = 0

    for i in s:
        if i == "(" or i == "{" or i == "[":
            stack.append(i)
        elif i == ")":
            if stack and stack[-1] == "(":
                stack.pop()
            else:
                unmatched += 1
        elif i == "}":
            if stack and stack[-1] == "{":
                stack.pop()
            else:
                unmatched += 1
        elif i == "]":
            if stack and stack[-1] == "[":
                stack.pop()
            else:
                unmatched += 1

    unmatched += len(stack)
    return unmatched

inp = input("Enter Input : ")
count = Matching(inp)
print(count)

if count == 0:
    print("Perfect ! ! !")
