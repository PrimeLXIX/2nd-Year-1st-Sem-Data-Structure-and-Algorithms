def add_scoop(scoop_list, flavor):
    scoop_list.append(flavor)

def remove_scoop(scoop_list):
    if scoop_list:
        removed = scoop_list.pop()
        print(f"Removed {removed} from the ice cream.")
        return removed
    else:
        print("No scoops to remove.")

def count(scoop_list, flavor):
    return scoop_list.count(flavor)

scoop_list = []
flavors = input("Enter ice cream flavors (comma separated, must start with 'cone' and end with 'cherry'): ").split(", ")

for flavor in flavors:
    add_scoop(scoop_list, flavor.strip())

if scoop_list[0] != "cone" or scoop_list[-1] != "cherry":
    print("Ice cream is incomplete.")
else:
    print("Yummy! Correct ice cream order!")

flavor_count = input("Which scoop do you want to count? ")
print(f"{flavor_count} appears {count(scoop_list, flavor_count)} times.")

choice = input("Do you want to remove the last scoop? (yes/no): ").lower()
if choice == "yes":
    remove_scoop(scoop_list)

print("Final ice cream stack:", scoop_list)