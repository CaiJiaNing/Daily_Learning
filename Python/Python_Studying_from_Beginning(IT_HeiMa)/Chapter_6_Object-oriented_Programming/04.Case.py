class Student:
    def __init__(self, name, Chinese_Score, Math_Score, English_Score):
        self.name = name
        self.Chinese = Chinese_Score
        self.Math = Math_Score
        self.English = English_Score

    def __str__(self):
        return f"Name: {self.name} | Chinese: {self.Chinese} | Math: {self.Math} | English: {self.English} | Total: {self.Chinese + self.Math + self.English}"

    def update_score(self, Chinese_Score=None, Math_Score=None, English_Score=None):
        if Chinese_Score is not None:
            self.Chinese = Chinese_Score

        if Math_Score is not None:
            self.Math = Math_Score

        if English_Score is not None:
            self.English = English_Score

        return f"Updated Scores: Chinese: {self.Chinese} | Math: {self.Math} | English: {self.English} | Total: {self.Chinese + self.Math + self.English}"



class EduManagementSystem:
    system_version = '1.0'
    system_name = 'EduManagement System'

    def __init__(self):
        self.student_dict = {}  # Dictionary to store student objects

    def get_valid_score(self, subject, allow_empty=False):
        while True:
            # 修复：将提示语合并到 input 里面
            prompt = f"Enter {subject} score"
            if allow_empty:
                prompt += " (leave empty to keep current)"
            
            score_input = input(prompt + ": ").strip()

            if not score_input:
                if allow_empty:
                    return None
                print(f"{subject} score cannot be empty.")
                continue

            try:
                score = int(score_input)
                if 0 <= score <= 100:
                    return score
                else:
                    print(f"Invalid {subject} score. Please enter a score between 0 and 100.")
            except ValueError:
                print(f"Invalid input. Please enter a valid integer for {subject} score.")

    def get_valid_name(self):
        while True:
            name = input("Enter the name of the student: ").strip()
            if not name:
                print("Name cannot be empty. Please try again.")
                continue
            return name.title() 
        
    def add_score(self):

        student_name = self.get_valid_name().title()

        if student_name in self.student_dict:
            print(f"Student {student_name} already exists.")
            return
        
        Chinese_Score = self.get_valid_score("Chinese")
        Math_Score = self.get_valid_score("Math")
        English_Score = self.get_valid_score("English")

        student = Student(student_name, Chinese_Score, Math_Score, English_Score)
        self.student_dict[student_name] = student

        print(f"Added successfully -> {student}")
        return

    def update_score(self):
        student_name = self.get_valid_name()
        if student_name not in self.student_dict:
            print(f"Student {student_name} does not exist.")
            return

        student = self.student_dict[student_name]
        print(f"{student_name}'s current scores: Chinese: {student.Chinese} | Math: {student.Math} | English: {student.English} | Total: {student.Chinese + student.Math + student.English}")
        
        
        Chinese_Score = self.get_valid_score("Chinese", allow_empty=True)
        Math_Score = self.get_valid_score("Math", allow_empty=True)
        English_Score = self.get_valid_score("English", allow_empty=True)

        student.update_score(Chinese_Score, Math_Score, English_Score)
        print(f"Updated successfully -> {student}")
        
        return

    def delete_student(self):
        student_name = self.get_valid_name()

        if student_name not in self.student_dict:
            print(f"Student {student_name} does not exist.")
            return
        
        student = self.student_dict[student_name]
        del self.student_dict[student_name]
        print(f"Deleted successfully {student}")

        return

    def query_student(self):
        student_name = self.get_valid_name()
        if student_name not in self.student_dict:
            print(f"Student {student_name} does not exist.")
            return
        
        student = self.student_dict[student_name]
        while True:
            subject = input("Enter the subject to query (Chinese/Math/English/Total): ").title()
            if subject not in ["Chinese", "Math", "English", "Total"]:
                print("Invalid subject. Please enter Chinese, Math, English, or Total.")
                continue

            if subject == "Chinese":
                print(f"{student_name}'s Chinese score: {student.Chinese}")
            elif subject == "Math":
                print(f"{student_name}'s Math score: {student.Math}")
            elif subject == "English":
                print(f"{student_name}'s English score: {student.English}")
            elif subject == "Total":
                print(f"{student_name}'s Total score: {student.Chinese + student.Math + student.English}")
            
            break
        return

    def show_all_students(self):
        if not self.student_dict:
            print("No students found.")
            return

        for  student in self.student_dict.values():
            print(f"{student}")

        return

    def activate_system(self):
        print(f"\n Welcome to the Student Management System")
        print(f"\n System Version: {self.system_version}")
        print("1. Add Student's Scores")
        print("2. Update Student's Scores")
        print("3. Delete Student's Scores")
        print("4. Query Student's Scores")
        print("5. Show All Students' Scores")
        print("6. Exit")

        while True:
            choice = input("Enter your choice (1-6): ")
            match choice:
                case "1":
                    self.add_score()
                case "2":
                    self.update_score()
                case "3":
                    self.delete_student()
                case "4":
                    self.query_student()
                case "5":
                    self.show_all_students()
                case "6":
                    print("Exiting the system.")
                    break
                case _:
                    print("Invalid choice. Please enter a number between 1 and 6.")
            continue

if __name__ == "__main__":
    system = EduManagementSystem()
    system.activate_system()