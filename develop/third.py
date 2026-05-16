class Member:
    def __init__(self, name, age, role):
        self.name = name
        self.age = age
        self.role = role

    def show(self):
        print(self.name, self.age, self.role)

soyo = Member("soyo",16,"ba")   
soyo.show()