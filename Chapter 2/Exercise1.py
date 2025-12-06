def add_patient(queue, patient):
    queue.append(patient)

def serve_patient(queue):
    if queue:
        return queue.pop(0)
    else:
        print("No patient is seeing the doctor right now.")

def show_queue(queue):
    for i, name in enumerate(queue):
        if i == len(queue) - 1:  
            print(name, end="") 
            if len(queue) > 1:
                print(" are seeing the doctor.")  
            elif len(queue) == 1:
                print(" is seeing the doctor.")
        else:
            print(name, end=", ")

count = 0
queue = []
add_patient(queue, "Alice")
add_patient(queue, "Bob")
add_patient(queue, "Cyld")

show_queue(queue)

print(f"{serve_patient(queue)} is seeing the doctor.")
show_queue(queue)
print(f"{serve_patient(queue)} is seeing the doctor.")
show_queue(queue)