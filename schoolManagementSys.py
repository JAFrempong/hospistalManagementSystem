class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
    
    def __str__(self):
        return f"{self.name} (ID:{self.student_id})" 
    
class Course:
    students = []
    max_capacity = 0
    def __init__(self, course_name, course_code):
        self.course_name = course_name
        self.course_code = course_code        
        
    def add_student(self, student):
        for i in self.students:
            if i.student_id == student.student.id:
                if self.max_capacity < 1:
                    self.students.append(student)
                    self.max_capacity +=1
                    print("Successfully")
                    return self.students 
            else:
                print("Course is full")   
            
    def is_full(self):
        if self.max_capacity == 10:
            return True
    
    def get_student_count(self):
        return len(self.max_capacity)
    
    def list_students(self):
        print(self.students)
    

class School(Course):
    school_list = []
    course_list = []
    name = ''
    def add_student(self, student):
        self.school_list.append(student)
   
    def add_course(self, course):
        self.course_list.append(course)
        
    def show_all_courses(self):
        return self.course_list
    
    def __str__(self):
        return  self.show_all_courses()
    
    
st1 = Student("Joseph", 132734)
print(st1.__str__())
course1 = Course("Programing", "ITC154")
course1.add_student(st1)
print(course1.get_student_count)
course = Course("Programing", "ITC154")
course.add_student(st1)
course.list_students()
