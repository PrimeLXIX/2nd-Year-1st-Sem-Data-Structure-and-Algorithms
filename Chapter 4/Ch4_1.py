def natural_sum(n):
    if n == 0:
        return 0
    return n + natural_sum(n-1)

def print_num(n):
    if n == 1:
        print("1", end="")
    else:
        print_num(n-1)
        print(f" + {n}",end="")

print(" *** Natural sum ***")
num = int(input("Enter number : ")) 
print_num(num)
print(f" = {natural_sum(num)}")
print("===== End of program =====")