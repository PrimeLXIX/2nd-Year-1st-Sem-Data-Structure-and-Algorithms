class CashierQueue:
    def __init__(self, max_size=None, service_time=1):
        self.queue = []
        self.timers = []
        self.max_size = max_size
        self.service_time = service_time

    def enqueue(self, person):
        if self.max_size is None or len(self.queue) < self.max_size:
            self.queue.append(person)
            self.timers.append(self.service_time)
            return True
        return False

    def process_one_minute(self):
        if self.queue:
            self.timers[0] -= 1
            if self.timers[0] <= 0:
                self.queue.pop(0)
                self.timers.pop(0)

    def __len__(self):
        return len(self.queue)

    def __repr__(self):
        return str(self.queue)


def simulate_queue(people_str):
    main = list(people_str)
    cashier1 = CashierQueue(max_size=5, service_time=3)
    cashier2 = CashierQueue(max_size=5, service_time=2)
    minute = 0
    while main:
        minute += 1
        cashier1.process_one_minute()
        cashier2.process_one_minute()
        person = main.pop(0)
        if not cashier1.enqueue(person):
            cashier2.enqueue(person)
        print(minute, main, cashier1.queue, cashier2.queue)


people = input("Enter people : ")
simulate_queue(people)

