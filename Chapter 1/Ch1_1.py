def count_unmatched(s):
    stack = []
    close_to_open = {')': '(', '}': '{', ']': '['}
    unmatched = 0

    for c in s:
        if c in close_to_open:
            if stack and stack[-1] == close_to_open[c]:
                stack.pop()
            else:
                unmatched += 1
        elif c in close_to_open.values():
            stack.append(c)

    unmatched += len(stack)
    return unmatched

inp = input("Enter Input : ")
count = count_unmatched(inp)
print(count)

if count == 0:
    print("Perfect ! ! !")
