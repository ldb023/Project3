#student class stores student info and completed courses

class Student:
    def __init__(self, name, major, max_credits=4.5):
        self.name = name
        self.major = major
        self.completed_courses = []  #list of course_id strings
        self.max_credits = max_credits

    def add_completed_course(self, course_id):
        #mark a course as completed
        if course_id not in self.completed_courses:
            self.completed_courses.append(course_id)

    def has_completed(self, course_id):
        #check if student has completed a course
        return course_id in self.completed_courses

    def __str__(self):
        completed_str = ", ".join(self.completed_courses) if self.completed_courses else "none"
        return self.name + " (" + self.major + ") - completed: " + completed_str