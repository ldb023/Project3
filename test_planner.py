#test file for course planner
#runs through all the key operations

from course import Course
from student import Student
from schedule import Schedule, CycleError
from csv_loader import load_courses
from linked_list import LinkedList
from stack import Stack

def test_linked_list():
    print("--- testing linked list ---")
    ll = LinkedList()
    ll.prepend("CSCI204")
    ll.prepend("PHYS211")
    ll.prepend("MATH202")
    print("list: " + str(ll))
    print("size: " + str(len(ll)))
    print("contains PHYS211: " + str(ll.contains("PHYS211")))
    print("contains ECEG100: " + str(ll.contains("ECEG100")))
    ll.remove("PHYS211")
    print("after removing PHYS211: " + str(ll))
    print()

def test_stack():
    print("--- testing stack ---")
    s = Stack()
    s.push("MATH201")
    s.push("CSCI203")
    s.push("MATH202")
    print("stack: " + str(s))
    print("top: " + str(s.top()))
    print("pop: " + str(s.pop()))
    print("pop: " + str(s.pop()))
    print("stack after pops: " + str(s))
    print()

def test_course():
    print("--- testing course ---")
    c = Course("Data Structures", "CSCI204", "both", 3, 1)
    c.add_prerequisite("CSCI203")
    c.add_prerequisite("MATH201")
    print(c)
    print("has prereq CSCI203: " + str(c.has_prerequisite("CSCI203")))
    print("available in fall: " + str(c.is_available("fall")))
    print()

def test_student():
    print("--- testing student ---")
    s = Student("Logan", "Computer Engineering", 18)
    s.add_completed_course("MATH201")
    s.add_completed_course("CSCI203")
    print(s)
    print("completed MATH201: " + str(s.has_completed("MATH201")))
    print()

def test_csv_loading():
    print("--- testing csv loading ---")
    courses = load_courses("data/bucknell_courses.csv")
    print("loaded " + str(len(courses)) + " courses")
    for course_id in courses:
        print("  " + str(courses[course_id]))
    print()
    return courses

def test_graph_building(courses):
    print("--- testing graph (adjacency list) ---")
    adj = {}
    for course_id in courses:
        adj[course_id] = LinkedList()

    for course_id in courses:
        course = courses[course_id]
        for prereq_id in course.prerequisites:
            if prereq_id in adj:
                adj[prereq_id].prepend(course_id)

    for course_id in adj:
        print(course_id + " -> " + str(adj[course_id]))
    print()

def test_schedule(courses):
    print("--- testing schedule generation ---")
    student = Student("Logan", "Computer Engineering", 18)

    #mark some courses as completed
    student.add_completed_course("MATH201")
    student.add_completed_course("MATH202")
    student.add_completed_course("CSCI203")
    student.add_completed_course("PHYS211")
    student.add_completed_course("ECEG100")

    print("student: " + str(student))

    schedule = Schedule(student, courses)
    schedule.generate_plan()
    schedule.print_schedule()

    #validate
    if schedule.validate_prerequisites():
        print("\nvalidation: all prerequisites satisfied!")
    else:
        print("\nvalidation: errors found!")
    print()

def test_cycle_detection():
    print("--- testing cycle detection ---")
    #create courses with a cycle: a -> b -> c -> a
    courses = {}
    a = Course("Course A", "A", "both")
    a.add_prerequisite("C")
    courses["A"] = a

    b = Course("Course B", "B", "both")
    b.add_prerequisite("A")
    courses["B"] = b

    c = Course("Course C", "C", "both")
    c.add_prerequisite("B")
    courses["C"] = c

    student = Student("Test", "Test", 18)
    schedule = Schedule(student, courses)

    try:
        schedule.generate_plan()
        print("error: should have detected cycle!")
    except CycleError as e:
        print("cycle detected correctly: " + str(e))
    print()

def test_empty_input():
    print("--- testing empty input ---")
    student = Student("Test", "Test", 18)
    schedule = Schedule(student, {})
    result = schedule.generate_plan()
    print("empty schedule: " + str(result))
    print()

def test_all_completed():
    print("--- testing all courses completed ---")
    courses = {}
    courses["A"] = Course("Course A", "A", "both")
    courses["B"] = Course("Course B", "B", "both")

    student = Student("Test", "Test", 18)
    student.add_completed_course("A")
    student.add_completed_course("B")

    schedule = Schedule(student, courses)
    result = schedule.generate_plan()
    schedule.print_schedule()
    print()

if __name__ == "__main__":
    test_linked_list()
    test_stack()
    test_course()
    test_student()
    courses = test_csv_loading()
    test_graph_building(courses)
    test_schedule(courses)
    test_cycle_detection()
    test_empty_input()
    test_all_completed()
    print("all tests passed!")
