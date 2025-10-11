def menu():
    print("\n===== Student Management System =====")
    print("1. Add student")
    print("2. View student")
    print("3. Update student")
    print("4. Search student")
    print("5. Delete student")
    print("6. Exit")
students=[]
def add_student():
    name=input("enter a name: ")
    roll=int(input("enter a roll number: "))
    marks=int(input("enter a marks: "))
    student={"name": name, "roll": roll, "marks": marks}
    students.append(student)
    print("student added successfully")
def view_student():
    if len(students)==0:
        print("No student record found")
    else:
        print("--- Student record ---")
        for s in students:
            print(f"Roll: {s['roll']} | Name: {s['name']} | Marks: {s['marks']}")
def update_student():
    roll_to_update=int(input("enter a roll: "))
    found=False
    for s in students:
        if s['roll']==roll_to_update:
            print(f"current name: {s['name']}, Marks: {s['marks']}")
            s['name']=input("enter a new name: ")
            s['marks']=int(input("enter a new marks: "))
            print("record update successfully!")
            found=True
            break
    if not found:
        print("Roll number not found")
def search_student():
    roll_to_search=int(input("enter a roll: "))
    found=False
    for s in students:
        if s['roll'] == roll_to_search:
            print(f"Found: Roll: {s['roll']} | Name: {s['name']} | Marks: {s['marks']}")
            found = True
            break
    if not found:
        print("Student not found.")
def delete_student():
    roll_to_delete=int(input("enter a roll: "))
    found=False
    for s in students:
        if s['roll']==roll_to_delete:
            students.remove(s)
            print("record deleted successfully")
            found=True
            break
    if not found:
        print("roll number not found")
while True:
    menu()
    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_student()
    elif choice == '3':
        update_student()
    elif choice == '4':
        search_student()
    elif choice == '5':
        delete_student()
    elif choice == '6':
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("Invalid choice! Try again.")
