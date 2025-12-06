def gcd(a, b):
    if b == 0:       
        return a
    if gcd(b, a%b) < 0:
        return gcd(b, a % b) * -1
    return  gcd(b, a % b)

inp = input("Enter Input : ").split()  
a = int(inp[0])
b = int(inp[1])

if a == 0 and b == 0:
    print("Error! must be not all zero.")
elif a <= b:
    print(f"The gcd of {b} and {a} is : {gcd(a, b)}")
elif b <= a:
    print(f"The gcd of {a} and {b} is : {gcd(a, b)}")
