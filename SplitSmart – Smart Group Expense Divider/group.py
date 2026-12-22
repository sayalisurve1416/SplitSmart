
def create_group(data):
    name = input("Enter group name: ").strip()

    if not name:
        print("Group name cannot be empty.")
        return

    if data["expenses"]:
        print("Cannot rename the group after expenses are added.")
        return

    data["group_name"] = name
    print("Group created successfully!")


def add_member(data):
    if not data["group_name"]:
        print("Please create a group first.")
        return

    name = input("Enter member name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    if any(member.lower() == name.lower()
           for member in data["members"]):
        print("Member already exists.")
        return

    data["members"].append(name)
    print(name, "added successfully!")


def show_members(data):
    print("\n------ GROUP MEMBERS ------")

    if not data["members"]:
        print("No members added yet.")
        return

    for number, member in enumerate(data["members"], start=1):
        print(number, ".", member)
