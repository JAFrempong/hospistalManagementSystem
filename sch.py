class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id

    def __str__(self):
        return f"{self.name}(ID:{self.student_id})"


class Course:
    def __init__(self, course_name, course_code, max_capacity=10):
        self.course_name = course_name
        self.course_code = course_code
        self.max_capacity = max_capacity
        self.students = []

    def add_student(self, student):
        if not self.is_full():
            self.students.append(student)
            return True
        return False

    def get_student_count(self):
        return len(self.students)

    def is_full(self):
        if self.max_capacity == len(self.students):
            return True

    def list_students(self):
        if self.students == []:
            print(f"No students enrolled in {self.course_name}")
        else:
            print(f"Students in {self.course_name}:")
            for student in self.students:
                print(f"- {student}")

    def __str__(self):
        return f"{self.course_name} ({self.course_code}) - Enrolled: {self.get_student_count()}/{self.max_capacity}"


class School:
    def __init__(self, name):
        self.name = name
        self.students = []
        self.courses = []

    def add_student(self, student):
        # Check if student_id is unique
        if not self.find_student_by_id(student.student_id):
            self.students.append(student)
            return True
        return False

    def add_course(self, course):
        # Check if course_code is unique
        if not self.find_course_by_code(course.course_code):
            self.courses.append(course)
            return True
        return False

    def enroll_student_in_course(self, student_id, course_code):
        student = self.find_student_by_id(student_id)
        course = self.find_course_by_code(course_code)

        if not student:
            print(f"Student with ID {student_id} not found")
            return False
        if not course:
            print(f"Course with code {course_code} not found")
            return False
        if course.is_full():
            print(f"Course {course.course_name} is full")
            return False

        if course.add_student(student):
            print(f"Successfully enrolled {student.name} in {course.course_name}")
            return True
        return False

    def show_all_courses(self):
        if not self.courses:
            print("No courses available")
        else:
            print(f"Courses at {self.name}:")
            for course in self.courses:
                print(f"- {course}")

    def find_student_by_id(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def find_course_by_code(self, course_code):
        for course in self.courses:
            if course.course_code == course_code:
                return course
        return None


# Example usage:
if __name__ == "__main__":
    # Create school
    school = School("Greenwood High")

    # Create students
    s1 = Student("Alice", "S001")
    s2 = Student("Bob", "S002")
    s3 = Student("Charlie", "S003")

    # Add students to school
    school.add_student(s1)
    school.add_student(s2)
    school.add_student(s3)

    # Create courses
    c1 = Course("Math 101", "MATH101", 2)  # Limited capacity for testing
    c2 = Course("Physics 101", "PHYS101")

    # Add courses to school
    school.add_course(c1)
    school.add_course(c2)

    # Enroll students
    school.enroll_student_in_course("S001", "MATH101")
    school.enroll_student_in_course("S002", "MATH101")
    school.enroll_student_in_course("S003", "MATH101")  # Should fail (course full)
    school.enroll_student_in_course("S001", "PHYS101")

    # Show all courses
    school.show_all_courses()

    # List students in a course
    c1.list_students()
    c2.list_students()