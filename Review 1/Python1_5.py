bid = input("Enter All Bid : ").split()
list = []
for i in bid:
    list.append(int(i))
count = len(bid)
if count == 1:
    print("not enough bidder")
else:
    bid = sorted(list)
    highest = bid[-1]
    second = bid[-2]
    if bid.count(highest) > 1:
        print("error : have more than one highest bid")
    else:
        print(f"winner bid is {highest} need to pay {second}")
