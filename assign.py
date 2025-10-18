class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        
    def __str__(self):
        return f"{self.name} (ID:S{self.student_id})"    
      
class Course:
    students=[]
    def __init__(self,course_name,course_code):
        self.course_name = course_name
        self.course_code = course_code
        self.max_capcity = 0
        
        
    def add_student(self,student):
        for i in self.students:
            if i.student_id == student.student_id:
                return "student already exist"

        if self.max_capcity < 10:
            self.students.append(student)
            self.max_capcity += 1

            return self.students
        else:
            return "course is full"
        
    def get_student_count(self):
        return len(self.students)
    
    def is_full(self):
        if self.max_capcity == 10:
            return True
        
    def list_students(self):
        for student in self.students:
            print (student.__str__())
            
    def __str__(self):
       return f"{self.course_name} ({self.course_code}) -Enrolled: {self.max_capcity}/10 " 
   
class School:
    def __init__(self,name):
        self.name=name
        self.students=[]
        self.courses=[]
        
    def add_student(self,student):
        for i in self.students:
            if i.student_id==student.student_id:
                return "student already exist"
        self.students.append(student)
        return self.students
    
    def add_course(self,course):
        for i in self.courses:
            if i.course_code==course.course_code:
                return 'already exist'
        self.courses.append(course)
        return self.courses
    
    def enroll_student_in_course(self,student_id,course_code):
        b=None
        c=None
        for student in self.students :
            if student.student_id == student_id:
                b=student
                break
        for course in self.courses:
            if course.course_code == course_code:
                c=course
                break

        for i in Course.students:
            if i.student_id == b.student_id:
                return "already enrolled"
        if b and c:
            c.add_student(b)
        else:
            return "either course code or student id does not exist"
    def find_student_by_id(self,student_id):
        for student in self.students:
            if student.student_id==student_id:
                return student
    def find_course_by_code(self):
        pass ##look at the find_student_byid method and do this question 

        
        


Bio = Student("Osei Bio Wisdom",2245)
Osei = Student("Father",2545)
# print(Osei.student_id)
# Jandra=Student("Jandra",225)
course1=Course("science",400)


print(course1.add_student(Bio))
course1.add_student(Osei)

# school1=School("Great Koss")
# school1.add_student(Bio)
# school1.add_course(course1)

# print(school1.add_course(course1))

# print(school1.enroll_student_in_course(2245,400))
# print(school1.find_student_by_id(2245))

# print(course1.__str__())
# print(course1.add_student(Bio))

# course1.list_students()
# course1.add_student(Jandra)
# print(course1.is_full())

# print(course1.get_student_count())

# print(Bio.__str__())

