
while True:
    print("\n--- Student Record System ---")
    print("[1] Add Student Record")
    print("[2] View Saved Records")
    print("[3] Exit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        name = input("Enter student name: ")
        
        try:
            grade = float(input("Enter student grade: "))
        except ValueError:
            print("Invalid grade! Please enter a number.")
            continue

        try:
            with open("students.txt", "a") as file:
                file.write(f"{name},{grade}\n")
            print("Record saved successfully!")
        except Exception as e:
            print("Error saving record:", e)

    elif choice == "2":
        try:
            with open("students.txt", "r") as file:
                records = file.readlines()

                if not records:
                    print("No records found yet.")
                else:
                    print("\n--- Saved Records ---")
                    for record in records:
                        name, grade = record.strip().split(",")
                        print(f"Name: {name} | Grade: {grade}")

        except FileNotFoundError:
            print("No records found yet.")

    elif choice == "3":
        print("Exiting program... Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1-3 only.")