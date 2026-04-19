#course class stores info about a single course

class Course:
    def __init__(self, name, course_id, semester_offered, credits=3, priority=1):
        self.name = name
        self.course_id = course_id
        self.prerequisites = []  #list of course_id strings
        self.semester_offered = semester_offered  #"fall", "spring", or "both"
        self.credits = credits
        self.priority = priority  #lower number = take sooner

    def add_prerequisite(self, prereq_id):
        #add a prerequisite course id
        if prereq_id not in self.prerequisites:
            self.prerequisites.append(prereq_id)

    def remove_prerequisite(self, prereq_id):
        #remove a prerequisite course id
        if prereq_id in self.prerequisites:
            self.prerequisites.remove(prereq_id)

    def has_prerequisite(self, prereq_id):
        #check if a course is a prerequisite
        return prereq_id in self.prerequisites

    def update_priority(self, new_priority):
        self.priority = new_priority

    def is_available(self, semester):
        #check if course is offered in given semester
        #semester should be "fall" or "spring"
        if self.semester_offered == "both":
            return True
        return self.semester_offered == semester

    def __str__(self):
        prereq_str = ", ".join(self.prerequisites) if self.prerequisites else "none"
        return self.course_id + " - " + self.name + " (" + str(self.credits) + " cr, " + self.semester_offered + ", prereqs: " + prereq_str + ")"

    def __repr__(self):
        return self.course_id
