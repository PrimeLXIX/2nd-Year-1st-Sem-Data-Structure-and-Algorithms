def simulate_queue(people_str):
    main = list(people_str)
    cashier1_queue = []
    cashier1_timers = []
    cashier2_queue = []
    cashier2_timers = []
    
    minute = 0
    while main:
        minute += 1

    if cashier1_queue:
        cashier1_timers[0] -= 1
        if cashier1_timers[0] <= 0:
            cashier1_queue.pop(0)
            cashier1_timers.pop(0)
        
    if cashier2_queue:
        cashier2_timers[0] -= 1
        if cashier2_timers[0] <= 0:
            cashier2_queue.pop(0)
            cashier2_timers.pop(0)
        
    person = main.pop(0)
    if len(cashier1_queue) < 5:
        cashier1_queue.append(person)
        cashier1_timers.append(3)
    else:
        cashier2_queue.append(person)
        cashier2_timers.append(2)
        
    print(minute, main, cashier1_queue, cashier2_queue)

people = input("Enter people : ")
simulate_queue(people)