class Student:
    def __init__(self, fullname):
        self.name = fullname
        print("adding new statement in database..")

s1 = Student("nikhil bishnoi")
print(s1.name)