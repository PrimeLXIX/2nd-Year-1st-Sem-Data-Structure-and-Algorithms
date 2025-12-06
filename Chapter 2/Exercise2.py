def enqueue(queue, person):
    queue.append(person)

def serve(queue):
    if queue:
        return f"{queue.pop(0)} is being served right now."
    return "No one is being served."

def show(queue):
    if queue:
        print("Queue:", ", ".join(queue))
    else:
        print("Queue is empty.")

queue = []

while True:
    command = input("Enter command (E name / S / Q): ").strip()

    if command.startswith("E "):  
        name = command[2:].strip()
        enqueue(queue, name)
        print(f"{name} joined the queue.")
        show(queue)

    elif command == "S":         
        print(serve(queue))
        show(queue)

    elif command == "Q":          
        print("Exiting program...")
        break

    else:
        print("Invalid command. Use E name / S / Q.")