from datetime import datetime
from datetime import timedelta

# ==================== Data Storage ====================

'''Declare that all members' elements are of type dict to prevent PyCharm from detecting false positives'''
members: list[dict] = []

# ==================== Tool Function ====================

def next_id(items):
    return max([x["id"] for x in items], default = 0) + 1


def today_str():
    return datetime.now().strftime("%Y-%m-%d")


def now_datetime_str():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def input_int(prompt):
    while True:
        s = input(prompt).strip()
        if s.isdigit():
            return int(s)
        print("Please enter the numerical code: ")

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
        "sport": sport,
        "status": "normal",
        "joined_at": today_str()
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
        rows = [i for i in members if keyword in i["name"] or keyword in i["phone"]]
    for i in rows:
        print(f"[{i['id']}] {i['name']} | phone:{i['phone']} | event:{i['sport']} | status:{i['status']} | membership time:{i['joined_at']}")


def edit_member():
    list_members()
    mid = input_int("Member ID to be edited: ")
    target = next((i for i in members if i["id"] == mid), None)
    if target is None:
        print("The member was not found!")
        return
    target["name"] = input(f"name({target['name']}): ").strip() or target["name"]
    target["phone"] = input(f"phone number({target['phone']}): ").strip() or target["phone"]
    target["sport"] = input(f"event({target['sport']}): ").strip() or target["sport"]
    status = input(f"status({target['status']}, Optional Normal/Pause/Loss): ").strip()
    if status:
        target["status"] = status
    print("Modified successfully!")


def delete_member():
    list_members()
    mid = input_int("\n Please enter the id to be deleted: ")
    members[:] = [i for i in members if i["id"] != mid]
    print("Delete completed")

# ==================== Main ====================

def main():
    while True:
        print("\n======== Sports Club Membership Management System =========")
        print("1.Add Member")
        print("2.Check All Member")
        print("3.Search by Name/Phone")
        print("4.Edit Member")
        print("5.Delete Member")
        print("0.Exit")
        op = input("Please choose:").strip()
        if op == "1":
            add_member()
        elif op == "2":
            list_members()
        elif op == "3":
            kw = input("key word:").strip()
            list_members(kw)
        elif op == "4":
            edit_member()
        elif op == "5":
            delete_member()
        elif op == "0":
            print("Thanks for using, bye!")
            break
        else:
            print("Invalid input, please select again.")


if __name__ == "__main__":
    main()