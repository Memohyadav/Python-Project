class Student:

    def __init__(self,marks):
        self.marks = marks

    def __add__(self,val):
        return self.marks + val.marks

    def __sub__(self,val):
        return self.marks - val.marks

    def __mul__(self,val):
        return self.marks * val.marks

    def __div__(self,val):
        return self.marks / val.marks

s1 = Student(33)
s2 = Student(40)
print(s1 + s2)
print(s1 - s2)
print(s1 * s2)
print((s1 / s2))

