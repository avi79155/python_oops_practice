class Studente:

    college_name = "lbasc"

    def __init__(self,name,age,mark,fees):
        self.name = name
        self.age = age
        self.mark = mark
        self.__fees = fees

    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("mark:",self.mark)

    def update_mark(self,new_mark):
        self.mark = new_mark
    def get_fees(self):
        return self.__fees

    @classmethod
    def change_college(cls,new_college):
        cls.college_name = new_college

    @staticmethod
    def is_pass(mark):
        if mark >= 35:
            return True
        else:
            return False

class gradestudent(Studente):
    def __init__(self,name,age,mark,fess):
        super().__init__(name,age,mark,fess)
        self.grade = "A"

    def display(self):
        print("name:",self.name)
        print("age:",self.age)  
        print("mark:",self.mark)
        print("grade:",self.grade)
        
s1 = Studente("John", 20, 85, 5000)
s1.display()
s1.update_mark(90)
print("Updated mark:", s1.mark)
print("Fees:", s1.get_fees())
s1.display()

g1 = gradestudent("Alice", 22, 95, 6000)
g1.display()