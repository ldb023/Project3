#main program for course planner
#csci 204 project 3

from course import Course
from student import Student
from schedule import Schedule, CycleError
from csv_loader import load_courses

def print_menu():
    print("\n--- course planner ---")
    print("1. view all courses")
    print("2. search for a course")
    print("3. add completed course")
    print("4. view completed courses")
    print("5. generate schedule")
    print("6. view schedule")
    print("7. validate schedule")
    print("8. view graph (adjacency list)")
    print("9. quit")

def view_all_courses(courses):
    print("\n--- all courses ---")
    if len(courses) == 0:
        print("no courses loaded")
        return
    for course_id in courses:
        print(courses[course_id])

def search_course(courses):
    query = input("enter course id to search: ").strip().upper()
    if query in courses:
        print("\nfound: " + str(courses[query]))
    else:
        #try partial match
        found = False
        for course_id in courses:
            if query in course_id or query.lower() in courses[course_id].name.lower():
                print("found: " + str(courses[course_id]))
                found = True
        if not found:
            print("no course found matching '" + query + "'")

def add_completed(student, courses):
    course_id = input("enter course id to mark as completed: ").strip().upper()
    if course_id in courses:
        student.add_completed_course(course_id)
        print(course_id + " marked as completed")
    else:
        print("course not found: " + course_id)

def view_completed(student):
    print("\n--- completed courses ---")
    if len(student.completed_courses) == 0:
        print("no courses completed yet")
    else:
        for c in student.completed_courses:
            print("  " + c)

def view_graph(courses):
    #show the adjacency list representation
    from linked_list import LinkedList

    print("\n--- adjacency list (prerequisite edges) ---")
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

def main():
    #load courses from csv
    print("loading courses...")
    courses = load_courses("data/bucknell_cmeg.csv")

    if len(courses) == 0:
        print("no courses loaded, exiting")
        return

    print("loaded " + str(len(courses)) + " courses")

    #create student
    name = input("enter your name: ").strip()
    major = input("enter your major: ").strip()
    max_cr = input("max credits per semester (default 4.5): ").strip()
    if max_cr == "":
        max_cr = 4.5
    else:
        try:
            max_cr = float(max_cr)
        except ValueError:
            max_cr = 4.5

    student = Student(name, major, max_cr)
    schedule = None

    #main loop
    while True:
        print_menu()
        choice = input("choose an option: ").strip()

        if choice == "1":
            view_all_courses(courses)

        elif choice == "2":
            search_course(courses)

        elif choice == "3":
            add_completed(student, courses)

        elif choice == "4":
            view_completed(student)

        elif choice == "5":
            #generate schedule
            schedule = Schedule(student, courses)
            try:
                schedule.generate_plan()
                print("\nschedule generated successfully!")
                schedule.print_schedule()
            except CycleError as e:
                print("\nerror: " + str(e))
                print("cannot generate schedule due to circular prerequisites")

        elif choice == "6":
            if schedule is not None:
                schedule.print_schedule()
            else:
                print("no schedule generated yet, choose option 5 first")

        elif choice == "7":
            if schedule is not None:
                if schedule.validate_prerequisites():
                    print("schedule is valid - all prerequisites satisfied")
                else:
                    print("schedule has errors")
            else:
                print("no schedule generated yet")

        elif choice == "8":
            view_graph(courses)

        elif choice == "9":
            print("goodbye!")
            break

        else:
            print("invalid choice, try again")

if __name__ == "__main__":
    main()