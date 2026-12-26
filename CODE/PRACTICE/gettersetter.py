class Student:
    def __init__(self, marks):
        self._marks = marks

    def get_marks(self):
        return self._marks

    def set_marks(self, value):
        self._marks = value

s = Student(85)
s.set_marks(92)
print(s.get_marks())   # 92