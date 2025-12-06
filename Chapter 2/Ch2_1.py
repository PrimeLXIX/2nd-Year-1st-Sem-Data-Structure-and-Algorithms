def queue_program():
    queue = []
    commands = input("Enter Input : ").split(",")

    for cmd in commands:
        cmd = cmd.strip()

        if cmd.startswith("E "):
            value = cmd.split()[1]
            queue.append(value)
            print(f"Add {value} index is {len(queue) - 1}")

        elif cmd == "D":
            if queue:
                removed = queue.pop(0)
                print(f"Pop {removed} size in queue is {len(queue)}")
            else:
                print("-1")

    if queue:
        print(f"Number in Queue is :  {queue}")
    else:
        print("Empty")

queue_program()
