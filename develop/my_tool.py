members = []


try:
    with open("members.txt", "r", encoding="utf-8")as f:
        for line in f:
            members.append(line.strip())
except:
    pass 

def show():
    print("\n--- members ---")
    for m in members:
        print("-", m)

def add():
    new = input("new member?").strip()
    if new in members:
        print("have been in band")
    else:
        members.append(new)
        save()
        print(new, "have joined")

def save():
    with open("members.txt", "w", encoding="utf-8")as f:
        for m in members:
            f.write(m + "\n")

def dele():
    rem = input("who should be deleted?").strip()
    if rem in members:
        members.remove(rem)
        save()
        print(rem, "have deleted")
    else:
        print("not the member")

while True:
    print("\n1.read 2.add. 3.delete. 4 exit")
    c = input().strip()
    if c=="1":
        show()
    elif c == "2":
        add()
    elif c == "3":
        dele()
    elif c == "4":
        break
        
