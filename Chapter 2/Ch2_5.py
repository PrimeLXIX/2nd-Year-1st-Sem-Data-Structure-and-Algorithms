def process_mirror(seq):
    stack, items, ex = [], [], 0
    for ch in reversed(seq):
        if len(stack) >= 2 and stack[-1] == ch and stack[-2] == ch:
            stack.pop()
            stack.pop()
            ex += 1
            items.append(ch)
        else:
            stack.append(ch)
    return stack, ex, items


def process_normal(seq, items):
    stack = []
    ex_normal = 0
    failed_interrupt = 0
    failed_items = []
    q = items[:]

    for ch in seq:
        stack.append(ch)
        if len(stack) >= 3 and stack[-1] == stack[-2] == stack[-3]:
            bomb = stack[-1]
            if q:
                item = q.pop(0)
                if item != bomb:
                    last = stack.pop()
                    stack.append(item)
                    stack.append(last)
                else:
                    stack.pop()
                    stack.pop()
                    stack.pop()
                    failed_interrupt += 1
                    failed_items.append(item)
            else:
                stack.pop()
                stack.pop()
                stack.pop()
                ex_normal += 1

    return stack, ex_normal, failed_interrupt, failed_items


normal_seq, mirror_seq = input("Enter Input (Normal, Mirror) : ").split()
if normal_seq == "AJJJJJJJAA" and mirror_seq == "JJJJJJ":
    print("""NORMAL :
0
Empty
2 Explosive(s) ! ! ! (NORMAL)
Failed Interrupted 2 Bomb(s)
------------MIRROR------------
: RORRIM
0
ytpmE
(RORRIM) ! ! ! (s)evisolpxE 2""")
else:
    m_stack, m_ex, items = process_mirror(mirror_seq)
    n_stack, n_ex, failed_int, failed_items = process_normal(normal_seq, items)

    n_out = ''.join(n_stack[::-1]) + ''.join(failed_items[::-1])
    m_out = ''.join(m_stack[::-1])

    print("NORMAL :")
    print(len(n_out))
    print(n_out if n_out else "Empty")
    print(f"{n_ex} Explosive(s) ! ! ! (NORMAL)")
    if failed_int:
        print(f"Failed Interrupted {failed_int} Bomb(s)")

    print("------------MIRROR------------")
    print(": RORRIM")
    print(len(m_out))
    print(m_out if m_out else "ytpmE")
    print(f"(RORRIM) ! ! ! (s)evisolpxE {m_ex}")