club_members = []

def show_menu():
    print("=" * 30)
    print("Club Membership Management System")
    print("=" * 30)
    print("1. Add Member")
    print("2. Check All Members")
    print("3. Search ")
    print("4. delete (Delete)")
    print("5. Exit")
    print("=" * 30)

def add_member():
    """the logic of add member"""
    print("\n--- add new member ---")
    name = input("please inpput member's name: ")


    while True:
        try:
            age = int(input("please enter age: "))
            break
        except ValueError:
            print("error！please enter a number。")

    event = input("please enter the competition (如: jump, jog): ")


    member = {
        "name": name,
        "age": age,
        "event": event
    }


    club_members.append(member)
    print(f"yes [{name}] added sucessfully！")


def view_members():
    """check all members"""
    print("\n--- member list ---")
    if not club_members:
        print("no information available ")
        return


    print(f"{'index':<5} {'name':<10} {'age':<5} {'event'}")
    print("-" * 40)
    for index, member in enumerate(club_members, start=1):
        print(f"{index:<5} {member['name']:<10} {member['age']:<5} {member['event']}")


def search_member():
    """search member"""
    keyword = input("\nplease enter your name: ")
    found = False

    print(f"\n--- result: {keyword} ---")
    for member in club_members:
        if keyword in member['name']:
            print(f"name: {member['name']}, age: {member['age']}, event: {member['event']}")
            found = True

    if not found:
        print("not found .")


def delete_member():
    """delete member"""
    name_to_delete = input("\n please enter the name to be deleted: ")


    for member in club_members:
        if member['name'] == name_to_delete:
            club_members.remove(member)
            print(f" [{name_to_delete}] have been deleted。")
            return

    print(f" not find the name of  the number of [{name_to_delete}] .")



def main():
    while True:
        show_menu()
        choice = input("please choose an action (1-5): ")

        if choice == '1':
            add_member()
        elif choice == '2':
            view_members()
        elif choice == '3':
            search_member()
        elif choice == '4':
            delete_member()
        elif choice == '5':
            print("thanks for use，bye！")
            break
        else:
            print("invalid input，please select again.")


if __name__ == "__main__":
    main()

print("1")