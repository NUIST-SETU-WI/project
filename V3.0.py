from datetime import datetime
from datetime import timedelta
from typing import Any

# ==================== Data Storage ====================

'''Declare that all members' elements are of type dict to prevent PyCharm from detecting false positives'''

members: list[dict[str, Any]] = []
subscriptions: list[dict[str, Any]] = []
checkins: list[dict[str, Any]] = []
plans: list[dict[str, Any]]= [
    {"id": 1, "name": "Multi-use card", "plan_type": "count",
     "price": 300, "total_count": 10, "valid_days": None},
    {"id": 2, "name": "Monthly card", "plan_type": "duration",
     "price": 200, "total_count": None, "valid_days": 30},]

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


def add_days(date_str, days):
    d = datetime.strptime(date_str, "%Y-%m-%d")
    return (d + timedelta(days = days)).strftime("%Y-%m-%d")

# ==================== Membership Management ====================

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


def member_menu():
    while True:
        print("\n==== Membership Management ====")
        print("1.Add Member")
        print("2.Check All Member")
        print("3.Search by Name/Phone")
        print("4.Edit Member")
        print("5.Delete Member")
        print("0.Return")
        op = input("Please choose: ").strip()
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
            break
        else:
            print("Invalid input, please select again.")

# ==================== Card type management ====================

def list_plans():
    print("\n--- Card type list ---")
    for i in plans:
        if i["plan_type"] == "count":
            t = "Multi-use card"
            extra = f"{i['total_count']}times"
        else:
            t = "Time limit card"
            extra = f"{i['valid_days']}days"
        print(f"[{i['id']}] {i['name']} | {t} | {i['price']}Yuan | {extra}")


def add_plan():
    name = input("Card type name: ").strip()
    plan_type = input("type (count / duration): ").strip()
    if plan_type not in ("count", "duration"):
        print("Invalid type")
        return
    price = float(input("Price: ").strip() or 0)
    total_count = None
    valid_days = None
    if plan_type == "count":
        try:
            total_count = int(input("Times: ").strip())
        except ValueError:
            print("The number of times must be an integer")
            return
    else:
        try:
            valid_days = int(input("Valid days: ").strip())
        except ValueError:
            print("The number of days must be an integer")
            return
    plans.append({
        "id": next_id(plans),
        "name": name,
        "plan_type": plan_type,
        "price": price,
        "total_count": total_count,
        "valid_days": valid_days
    })
    print("New card type successfully added")


def plan_menu():
    while True:
        print("\n==== Card type management ====")
        print("1.View card type")
        print("2.Add new card types")
        print("3.Delete card type")
        print("0.Retuen")
        op = input("Please choose: ").strip()
        if op == "1":
            list_plans()
        elif op == "2":
            add_plan()
        elif op == "3":
            list_plans()
            pid = input_int("Card type to be deleted ID: ")
            plans[:] = [i for i in plans if i["id"] != pid]
            print("Delete completed")
        elif op == "0":
            break
        else:
            print("Invalid input, please select again.")

# ==================== Card Application Service ====================

def list_subscriptions():
    print("\n--- Membership Record ---")
    member_dict = {i["id"]: i["name"] for i in members}
    if not subscriptions:
        print("No membership available")
        return
    for s in subscriptions:
        if s["total_count"]:
            remain = f"{s['remaining_count']}/{s['total_count']}"
        else:
            remain = "-"
        print(f"[{s['id']}] member:{member_dict.get(s['member_id'], 'unknown')} | "f"sort:{s['plan_name']} | start_date:{s['start_date']} | "f"end_date:{s['end_date'] or '-'} | remain:{remain} | status:{s['status']}")


def subscribe():
    if not members:
        print("Please add a new member first")
        return
    list_members()
    mid = input_int("Select membership ID: ")
    if not any(i["id"] == mid for i in members):
        print("Member does not exist")
        return
    list_plans()
    pid = input_int("Select card type ID: ")
    plan = next((i for i in plans if i["id"] == pid), None)
    if not plan:
        print("Card type does not exist")
        return
    start = today_str()
    if plan["plan_type"] == "duration":
        end = add_days(start, plan["valid_days"])
        total = None
        remain = None
    else:
        end = None
        total = plan["total_count"]
        remain = plan["total_count"]
    subscriptions.append(
    {
        "id": next_id(subscriptions),
        "member_id": mid,
        "plan_id": plan["id"],
        "plan_name": plan["name"],
        "start_date": start,
        "end_date": end,
        "total_count": total,
        "remaining_count": remain,
        "status": "Effective"
    })
    print("Card application successful!")


def subscription_menu():
    while True:
        print("\n==== Card Application Service ====")
        print("1.View Membership")
        print("2.Apply for a Card")
        print("0.Return")
        op = input("Please choose: ").strip()
        if op == "1":
            list_subscriptions()
        elif op == "2":
            subscribe()
        elif op == "0":
            break
        else:
            print("Invalid input, please select again.")

# ==================== Check in ====================

def current_sub(mid):
    subs = [i for i in subscriptions if i["member_id"] == mid and i["status"] == "Effective"]
    if not subs:
        return None
    subs.sort(key = lambda x: (x["end_date"] is None, x["end_date"] or "", x["id"]), reverse = True)
    return subs[0]


def checkin():
    if not members:
        print("Please add a new member first")
        return
    list_members()
    mid = input_int("Sign in member ID: ")
    if not any(i["id"] == mid for i in members):
        print("Member does not exist")
        return
    s = current_sub(mid)
    deducted = False
    if s:
        if s["total_count"]:
            if s["remaining_count"] <= 0:
                print("The number of secondary card attempts has been exhausted")
                return
            s["remaining_count"] -= 1
            deducted = True
            if s["remaining_count"] == 0:
                s["status"] = "used up"
            print(f"Number of successful buckles, remaining {s['remaining_count']} / {s['total_count']}")
        else:
            print(f"Deadline card check-in successful, expiration date {s['end_date']}")
    else:
        print("This member has no active membership and only records check-in")
    (checkins.append
    ({
        "id": next_id(checkins),
        "member_id": mid,
        "checked_at": now_datetime_str(),
        "deducted": deducted
    }))


def list_checkins():
    print("\n--- Recent check-in records ---")
    member_dict = {i["id"]: i["name"] for i in members}
    if not checkins:
        print("No sign in records available at the moment")
        return
    for c in checkins[-20:]:
        print(f"[{c['id']}] {member_dict.get(c['member_id'], '未知')} | "f"{c['checked_at']} | Deduction times:{'Yes' if c['deducted'] else 'No'}")


def checkin_menu():
    while True:
        print("\n==== Check in ====")
        print("1.Member Check-in")
        print("2.View check-in records")
        print("0.Return")
        op = input("Please choose: ").strip()
        if op == "1":
            checkin()
        elif op == "2":
            list_checkins()
        elif op == "0":
            break
        else:
            print("Invalid input, please select again.")

# ==================== Main ====================

def main():
    while True:
        print("\n======== Sports Club Membership Management System =========")
        print("1.Membership Management")
        print("2.Card type management")
        print("3.Card Application Service")
        print("4.Check in")
        print("0.Exit")
        op = input("Please choose: ").strip()
        if op == "1":
            member_menu()
        elif op == "2":
            plan_menu()
        elif op == "3":
            subscription_menu()
        elif op == "4":
            checkin_menu()
        elif op == "0":
            print("Thanks for using, bye!")
            break
        else:
            print("Invalid input, please select again.")


if __name__ == "__main__":
    main()