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


def list_members(keyword = ""):
    print("\n--- member list ---")
    rows = members
    if not members:
        print("No information available!")
        return
    if keyword:
        rows = [m for m in members if keyword in m["name"] or keyword in m["phone"]]
    for i in rows:
        print(f"[{i['id']}] {i['name']} | phone:{i['phone']} | event:{i['sport']}")


def delete_member():
    list_members()
    mid = input("\n Please enter the id to be deleted: ")
    members[:] = [m for m in members if m["id"] != mid]
    print("Delete completed")

# ==================== Main ====================

def main():
    while True:
        print("\n======== Sports Club Membership Management System =========")
        print("1.Add Member")
        print("2.Check All Member")
        print("3.Search by Name/Phone")
        print("4.Delete")
        print("5.Exit")
        op = input("Please choose:").strip()
        if op == "1":
            add_member()
        elif op == "2":
            list_members()
        elif op == "3":
            kw = input("key word:").strip()
            list_members(kw)
        elif op == "4":
            delete_member()
        elif op == "5":
            print("Thanks for using, bye!")
            break
        else:
            print("Invalid input, please select again.")


if __name__ == "__main__":
    main()