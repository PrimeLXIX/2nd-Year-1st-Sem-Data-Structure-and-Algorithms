def Matching(paren):
    stack = []
    close_open = {")" : "(", "}" : "{", "]" : "["}

    for i in paren:
        if i in "({[":
            stack.append(i)
        elif i in ")}]":
            if len(stack) == 0:
                return f"{paren} close paren excess"
            top = stack.pop()
            if close_open[i] != top:
                return f"{paren} Unmatch open-close"

    if len(stack) > 0:
        excess_parens = "".join(stack)
        return f"{paren} open paren excess {len(stack)} : {excess_parens}"

    return f"{paren} MATCH"

inp = input("Enter expresion : ")
print(Matching(inp))