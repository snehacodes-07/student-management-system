class Student:
    def __init__(self, name, marks, attendance):
        self.name = name
        self.marks = marks
        self.attendance = attendance

    def get_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 75:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "Fail"

    def attendance_status(self):
        if self.attendance < 50:
            return "Low Attendance ⚠️"
        else:
            return "Good"

    def display(self):
        print(f"{self.name} | Marks: {self.marks} | Grade: {self.get_grade()} | Attendance: {self.attendance}")