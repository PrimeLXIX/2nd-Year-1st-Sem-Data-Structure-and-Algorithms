class BankQueue:
    def __init__(self):
        self.queue = []
    
    def arrive(self, name, customer_type):
        if customer_type.upper() == "VIP":
            vip_count = 0
            for customer in self.queue:
                if customer[1] == "VIP":
                    vip_count += 1
                else:
                    break
            self.queue.insert(vip_count, (name, "VIP"))
        else:
            self.queue.append((name, "REGULAR"))
    
    def serve(self):
        if self.queue:
            served_customer = self.queue.pop(0)
            print(f"Served: {served_customer[0]}")
            return served_customer[0]
        else:
            print("No customers.")
            return None
    
    def view(self):
        if self.queue:
            names = [customer[0] for customer in self.queue]
            print(f"Queue: {names}")
        else:
            print("Queue: []")
    
    def process_commands(self, commands):
        commands = commands.strip().split(';')
        
        for command in commands:
            command = command.strip()
            if not command:
                continue
                
            parts = command.split()
            cmd = parts[0].upper()
            
            if cmd == "ARRIVE":
                name = parts[1]
                customer_type = parts[2]
                self.arrive(name, customer_type)
            elif cmd == "SERVE":
                self.serve()
            elif cmd == "VIEW":
                self.view()
            elif cmd == "EXIT":
                print("Exiting.")
                break

queue = BankQueue()

user_input = input("Input: ")
queue.process_commands(user_input)