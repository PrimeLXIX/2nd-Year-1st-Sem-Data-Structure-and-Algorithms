def infix_to_postfix(infix):
    values = {"+" : 1, "-" : 1, "*" : 2, "/" : 2, "^" : 3}
    stack = []
    postfix = ""
    operators = "+-*/^"

    for char in infix:
        if char not in operators and char not in "()":
            postfix += char
        elif char == "(":
            stack.append(char)
        elif char == ")":
            while stack and stack[-1] != "(":
                postfix += stack.pop()
            stack.pop()
        elif char in operators:
            while (stack and stack[-1] != "(" and values[stack[-1]] >= values[char]):
                postfix += stack.pop()
            stack.append(char)
    while stack:
        postfix += stack.pop()

    return postfix
infix = input("Enter Infix : ")
postfix = infix_to_postfix(infix)
print(f"Postfix : {postfix}")
