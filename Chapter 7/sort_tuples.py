I = [(-5, 3), (2, 1), (-3, -3), (7, 2), (2,2)]

sorted_I = sorted(I, key=lambda t: t[1])

print(sorted_I)

Rsorted_I = sorted(I, key=lambda t: -t[1])

print(Rsorted_I)