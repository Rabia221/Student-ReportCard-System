class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        self.average = sum(marks) / len(marks)

    def get_grade(self):
        if self.average >= 80:
            return "A"
        elif self.average >= 60:
            return "B"
        elif self.average >= 40:
            return "C"
        else:
            return "F"

class ReportCardSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        name = input("Enter student name: ")
        marks = []
        for subject in ["Math", "English", "Science"]:
            mark = int(input(f"Enter marks for {subject}: "))
            marks.append(mark)
        self.students.append(Student(name, marks))
        print(f"Student {name} added!\n")

    def view_report_cards(self):
        if not self.students:
            print("No students found!")
            return
        print("\n--- Report Cards ---")
        for s in self.students:
            print(f"{s.name}: Avg={s.average:.2f}, Grade={s.get_grade()}")

system = ReportCardSystem()
while True:
    print("\n1. Add Student\n2. View Report Cards\n3. Exit")
    choice = input("Choose: ")
    if choice == '1':
        system.add_student()
    elif choice == '2':
        system.view_report_cards()
    elif choice == '3':
        break
