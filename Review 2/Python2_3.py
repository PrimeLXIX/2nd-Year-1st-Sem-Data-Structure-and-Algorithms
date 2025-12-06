def RANGE(*args):
    result = []
    if len(args) == 1:
        start = 0.0
        end = float(args[0])
        step = 1.0

    elif len(args) == 2:
        start = float(args[0])
        end = float(args[1])
        step = 1.0
        
    elif len(args) == 3:
        start = float(args[0])
        end = float(args[1])
        step = float(args[2])
    else:
        return tuple(result)

    while (step > 0 and start < end - 1e-9) or (step < 0 and start > end + 1e-9):
        result.append(round(start, 6))
        start += step

    return tuple(result)

print('*** New Range ***')
n = [float(i) for i in input('Enter Input : ').split()]
if len(n) == 1:
    print(RANGE(n[0]))
elif len(n) == 2:
    print(RANGE(n[0], n[1]))
elif len(n) == 3:
    print(RANGE(n[0], n[1], n[2]))
