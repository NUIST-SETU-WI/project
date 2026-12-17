# ==================== Data Storage ====================

members = []

# ==================== Tool Function ====================

def next_id(items):
    return max([x["id"] for x in items], default = 0) + 1

# ==================== Function ====================

def add_member():
    name = input("name: ").strip()
    phone = input("phone number: ").strip()
    sport = input("sports events: ").strip()
    member =\
    {
        "id": next_id(members),
        "name": name,
        "phone": phone,
        "sport": sport
    }
    members.append(member)
    print("New member added successfully!")


def view_members():
    print("\n--- member list ---")
    if not members:
        print("no information available ")
        return


    print(f"{'index':<5} {'name':<10} {'phone':<5} {'sport'}")
    print("-" * 40)
    for index, member in enumerate(members, start=1):
        print(f"{index:<5} {member['name']:<10} {member['phone']:<5} {member['sport']}")


def search_member():
    keyword = input("\nplease enter your name: ")
    found = False

    print(f"\n--- result: {keyword} ---")
    for member in members:
        if keyword in member['name']:
            print(f"id: {member['id']}, name: {member['name']}, phone: {member['phone']}, sport: {member['sport']}")
            found = True

    if not found:
        print("not found .")


def delete_member():
    """delete member"""
    name_to_delete = input("\n please enter the name to be deleted: ")


    for member in members:
        if member['name'] == name_to_delete:
            members.remove(member)
            print(f" [{name_to_delete}] have been deleted。")
            return

    print(f" not find the name of  the number of [{name_to_delete}] .")

# ==================== Main ====================

def main():
    while True:
        print("======== Sports Club Membership Management System =========")
        print("1.Add Member")
        print("2.Check All Member")
        print("3.Search")
        print("4.Delete")
        print("5.Exit")
        op = input("please choose:").strip()
        if op == "1":
            add_member()
        elif op == "2":
            view_members()
        elif op == "3":
            search_member()
        elif op == "4":
            delete_member()
        elif op == "5":
            print("Thanks for using, bye!")
            break
        else:
            print("Invalid input, please select again.")


if __name__ == "__main__":
    main()