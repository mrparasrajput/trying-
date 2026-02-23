
import threading
import cv2

# -------------------- Child Class --------------------
class Child:
    def __init__(self, name, age, gender, height, weight, hair_color, eye_color, home_address, mobile_number, Aadharcard_number):
        self.name = name
        self.age = age
        self.gender = gender
        self.height = height
        self.weight = weight
        self.hair_color = hair_color
        self.eye_color = eye_color
        self.home_address = home_address
        self.mobile_number = mobile_number
        self.Aadharcard_number = Aadharcard_number

# -------------------- Register --------------------
def register_child():
    print("\n--- Register a Child ---")
    name = input("Enter name: ")
    age = input("Enter age: ")
    gender = input("Enter gender: ")
    height = input("Enter height: ")
    weight = input("Enter weight: ")
    hair_color = input("Enter hair color: ")
    eye_color = input("Enter eye color: ")
    home_address = input("Enter home address: ")
    mobile_number = input("Enter mobile number: ")
    Aadharcard_number = input("Enter Aadharcard number: ")

    return Child(name, age, gender, height, weight, hair_color, eye_color, home_address, mobile_number, Aadharcard_number)

# -------------------- Search --------------------
def search_child(children, name):
    for child in children:
        if child.name.lower() == name.lower():
            return child
    return None

# -------------------- Display --------------------
def display_child_info(child):
    if child:
        print("\n--- Child Found ---")
        print("Name:", child.name)
        print("Age:", child.age)
        print("Gender:", child.gender)
        print("Height:", child.height)
        print("Weight:", child.weight)
        print("Hair Color:", child.hair_color)
        print("Eye Color:", child.eye_color)
        print("Address:", child.home_address)
        print("Mobile:", child.mobile_number)
        print("Aadhar:", child.Aadharcard_number)
    else:
        print("Child not found.")

# -------------------- Main Menu --------------------
def main():
    children = []

    while True:
        print("\n========== Missing Child Identification ==========")
        print("1. Register a Child")
        print("2. Search for a Child")
        print("3. Face Recognition")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            child = register_child()
            children.append(child)
            print("✅ Child registered successfully.")

        elif choice == '2':
            name = input("Enter child's name to search: ")
            found_child = search_child(children, name)
            display_child_info(found_child)

        elif choice == '3':
            face_recognition_process()

        elif choice == '4':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

# -------------------- Entry Point --------------------
if __name__ == '__main__':
    main()
