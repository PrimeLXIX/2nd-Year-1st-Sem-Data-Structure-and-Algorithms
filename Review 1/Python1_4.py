def odd_list(al):
    ols = []
    for i in al:
        if i % 2 != 0:
            ols.append(i)
    return ols  


print(" ***Function Odd List***")
ls = [int(e) for e in input("Enter list numbers : ").split()]
opls = odd_list(ls)
print("Input list : ", ls, "\nOutput list : ", opls)