members = ["tomori", "anon", "soyo", "taki", "rana"]

print("=== MyGO!!!!! merber ===")
for m in members:
    print("-"+m)

print("\n--- search member ---")
name = input ("who is you find?").strip()
if name in members:
    print (name + " MyGO!!!!!'s member!")
else:
    print(name + " not the merber")

print("\n--- add merber ---")
new = input("new merber's name?").strip()
if new in members:
    print(new, "have been band")
else:
    members.append(new)
    print(new, "have joined!")
print("\n=== the latest members ===")
for m in members:
    print("-" + m)

print("\n--- delete member ---")
remove = input ("Who should be deleted").strip()
if remove in members:
    members.remove(remove)
    print(remove, "have deleted")
else:
    print(remove, "not the merber")

print("\n=== final merbers list===")
for m in members:
    print("-" + m)
