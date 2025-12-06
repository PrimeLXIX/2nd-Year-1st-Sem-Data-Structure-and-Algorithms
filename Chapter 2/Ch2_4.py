print(" ***Cafe***")
log_str = input("Log : ")

customers = []
parts = log_str.split("/")
cust_id = 1
for entry in parts:
    s_str, p_str = entry.split(",")
    s = int(s_str)
    p = int(p_str)
    customers.append((s, p, cust_id))  
    cust_id += 1

customers.sort(key=lambda x: x[0])

baristas = [0, 0]
queue = []
waiting_times = {}
timeline = []

time = 0
idx = 0
n = len(customers)

while idx < n or queue or any(t > time for t in baristas):
    while idx < n and customers[idx][0] == time:
        arrival, prep, cid = customers[idx]
        queue.append((arrival, prep, cid))
        idx += 1

    for b in range(2):
        if baristas[b] <= time and queue:
            arrival, prep, cid = queue.pop(0) 
            waiting_times[cid] = time - arrival
            finish_time = time + prep
            baristas[b] = finish_time
            timeline.append((finish_time, cid))

    time += 1

timeline.sort()

for t, cid in timeline:
    print(f"Time {t} customer {cid} get coffee")

max_wait_cust = max(waiting_times, key=lambda c: waiting_times[c])
max_wait_time = waiting_times[max_wait_cust]

if max_wait_time > 0:
    print(f"The customer who waited the longest is : {max_wait_cust}")
    print(f"The customer waited for {max_wait_time} minutes")
else:
    print("No waiting")
