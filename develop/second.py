members = ["tomori", "anon", "soyo", "taki", "rana"]

def show_members():
    print("\n---member list---")
    for m in members:
        print("-" + m)


def add_member():
    new = input("new member?").strip()
    if new in members:
        print(new, "have been in band")
    else:
        members.append(new)
        print(new, "have joined!")


def delete_member():
    remove = input("who should be deleted?").strip()
    if remove in members:
        members.remove(remove)
        print(remove, "have deleted")
    else:
        print(remove, "not the member")

while True:
    print("\n=== MyGO manage ===")
    print("1. show member")
    print("2. add member ")
    print("3. delete member")
    print("4. exit")

    choice = input("select :").strip()
    if choice == "1":
        show_members()
    elif choice == "2":
        add_member()
    elif choice == "3":
        delete_member()
    elif choice == "4":
        print("byebye")
        break
    else:
        print("input 1-4")
