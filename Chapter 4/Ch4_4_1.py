def display_rod(n):
    if n == 0:
        return 
    a = str(A[n-1]) if n-1 < len(A) else '|'
    b = str(B[n-1]) if n-1 < len(B) else '|'
    c = str(C[n-1]) if n-1 < len(C) else '|'
    print(f'{a}{b:^3}{c}')
    display_rod(n-1)

def rod_name(rod):
    return 'A' if rod is A else 'B' if rod is B else 'C'
    
def move(n, A, C, B):
    if n == 1:
        disk = A.pop()
        C.append(disk)
        print(f'move {disk} from  {rod_name(A)} to {rod_name(C)}')
        display_rod(len(A)+len(B)+len(C)+1)
        print()
        return 
    move(n-1, A, B, C)
    move(1, A, C, B)
    move(n-1, B, C, A)
    
n = 3
A, B, C =  list(range(n, 0, -1)), [], []
display_rod(n+1)
move(n, A, C, B)