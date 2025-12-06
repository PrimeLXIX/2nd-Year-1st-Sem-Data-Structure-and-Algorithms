class node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
    
    def __str__(self):
        return str(self.data)

def createList(l=[]):
    if not l:
        return None
    head = node(int(l[0]))
    current = head
    for item in l[1:]:
        current.next = node(int(item))
        current = current.next
    return head

def printList(H):
    current = H
    while current:
        print(current.data, end=' ')
        current = current.next
    print()

def mergeOrderesList(p, q):
    dummy = node(0)  
    tail = dummy
    
    while p and q:
        if p.data <= q.data:
            tail.next = p
            p = p.next
        else:
            tail.next = q
            q = q.next
        tail = tail.next
    
    if p:
        tail.next = p
    else:
        tail.next = q
    
    return dummy.next

inp = input('Enter 2 Lists : ').split()
L1 = inp[0].split(',')
L2 = inp[1].split(',')

LL1 = createList(L1)
LL2 = createList(L2)
print('LL1 : ', end='')
printList(LL1)
print('LL2 : ', end='')
printList(LL2)
m = mergeOrderesList(LL1, LL2)
print('Merge Result : ', end='')
printList(m)