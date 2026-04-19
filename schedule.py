#schedule class builds graph and generates semester plan

from linked_list import LinkedList
from stack import Stack

class CycleError(Exception):
    #raised when circular prerequisites are detected
    pass

class Schedule:
    def __init__(self, student, courses):
        #student is a Student object
        #courses is a dict of course_id -> Course object
        self.student = student
        self.courses = courses
        self.semesters = []  #list of lists, each inner list is a semester
        self.total_credits = 0

    def _build_graph(self):
        #build adjacency list from prerequisites
        #each course maps to a linked list of courses that depend on it
        adj = {}
        for course_id in self.courses:
            adj[course_id] = LinkedList()

        for course_id in self.courses:
            course = self.courses[course_id]
            for prereq_id in course.prerequisites:
                if prereq_id in adj:
                    #prereq points to this course (prereq must come first)
                    adj[prereq_id].prepend(course_id)

        return adj

    def _dfs(self, course_id, adj, visited, in_progress, stack):
        #recursive dfs for topological sort
        in_progress.append(course_id)
        visited.append(course_id)

        #visit all dependents
        for dependent_id in adj[course_id]:
            if dependent_id in in_progress:
                #cycle detected
                raise CycleError("circular prerequisite: " + course_id + " -> " + dependent_id)
            if dependent_id not in visited:
                self._dfs(dependent_id, adj, visited, in_progress, stack)

        #done with all dependents, push this course
        in_progress.remove(course_id)
        stack.push(course_id)

    def _topological_sort(self, adj):
        #run dfs topological sort on the graph
        visited = []
        in_progress = []
        stack = Stack()

        for course_id in adj:
            if course_id not in visited:
                self._dfs(course_id, adj, visited, in_progress, stack)

        #pop stack to get sorted order
        sorted_order = []
        while not stack.is_empty():
            sorted_order.append(stack.pop())

        return sorted_order

    def _filter_completed(self, sorted_order):
        #remove courses the student already completed
        remaining = []
        for course_id in sorted_order:
            if not self.student.has_completed(course_id):
                remaining.append(course_id)
        return remaining

    def _check_prereqs_met(self, course_id, completed_so_far):
        #check if all prerequisites for a course have been taken
        course = self.courses[course_id]
        for prereq_id in course.prerequisites:
            if prereq_id not in completed_so_far:
                return False
        return True

    def generate_plan(self):
        #main method - builds graph, sorts, assigns to semesters
        #returns list of semesters

        #step 1: build directed graph
        adj = self._build_graph()

        #step 2: run dfs topological sort
        sorted_order = self._topological_sort(adj)

        #step 3: filter out completed courses
        remaining = self._filter_completed(sorted_order)

        #step 4: assign to semesters
        self.semesters = []
        self.total_credits = 0

        #track what has been completed (start with student's completed courses)
        completed_so_far = []
        for c in self.student.completed_courses:
            completed_so_far.append(c)

        #alternate fall and spring starting from fall
        semester_names = ["fall", "spring"]
        semester_index = 0

        #keep going until all courses are scheduled
        courses_to_schedule = list(remaining)
        max_iterations = 20  #safety limit to avoid infinite loop

        iteration = 0
        while len(courses_to_schedule) > 0 and iteration < max_iterations:
            current_semester = semester_names[semester_index % 2]
            semester_label = current_semester + " " + str((semester_index // 2) + 1)
            semester_courses = []
            semester_credits = 0
            scheduled_this_round = []

            for course_id in courses_to_schedule:
                course = self.courses[course_id]

                #check if offered this semester
                if not course.is_available(current_semester):
                    continue

                #check if prerequisites are met
                if not self._check_prereqs_met(course_id, completed_so_far):
                    continue

                #check credit limit
                if semester_credits + course.credits > self.student.max_credits:
                    continue

                #schedule it
                semester_courses.append(course_id)
                semester_credits += course.credits
                scheduled_this_round.append(course_id)

            #add completed courses
            for c in scheduled_this_round:
                completed_so_far.append(c)
                courses_to_schedule.remove(c)

            if len(semester_courses) > 0:
                self.semesters.append({
                    "label": semester_label,
                    "courses": semester_courses,
                    "credits": semester_credits
                })
                self.total_credits += semester_credits

            semester_index += 1
            iteration += 1

        return self.semesters

    def validate_prerequisites(self):
        #check that the generated plan respects all prerequisites
        if len(self.semesters) == 0:
            return True

        completed = []
        for c in self.student.completed_courses:
            completed.append(c)

        for semester in self.semesters:
            for course_id in semester["courses"]:
                course = self.courses[course_id]
                for prereq_id in course.prerequisites:
                    if prereq_id not in completed:
                        print("ERROR: " + course_id + " scheduled before prerequisite " + prereq_id)
                        return False
            #add this semesters courses to completed
            for course_id in semester["courses"]:
                completed.append(course_id)

        return True

    def print_schedule(self):
        #print the generated schedule
        if len(self.semesters) == 0:
            print("no schedule generated yet")
            return

        print("\n" + "=" * 50)
        print("schedule for " + self.student.name)
        print("=" * 50)

        for semester in self.semesters:
            print("\n--- " + semester["label"] + " (" + str(semester["credits"]) + " credits) ---")
            for course_id in semester["courses"]:
                course = self.courses[course_id]
                print("  " + str(course))

        print("\ntotal credits: " + str(self.total_credits))
        print("=" * 50)
