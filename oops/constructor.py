class Student:
    def __init__(self,name):
        print("This is a constructor")
        self.name=name

stu1 = Student("Soham")
print(stu1.name)
