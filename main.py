"""
Author: Montavius Spratley Burford
Course: CSC 223
Assignment: M6 - Maps and Hash Tables

This file contains the main menu program.
It loads the schedule from courses.csv and lets the user
search the schedule in different ways.
"""

from schedule import Schedule


def print_menu() -> None:
    """
    Print the main menu options.
    """
    print("\nCourse Schedule System")
    print("----------------------")
    print("1. Display full schedule")
    print("2. Search by subject")
    print("3. Search by subject and catalog number")
    print("4. Search by instructor last name")
    print("5. Quit")


def main() -> None:
    # Create a Schedule object and load the CSV file
    schedule = Schedule()
    try:
        schedule.load_from_csv("courses.csv")
        print("Schedule data loaded from courses.csv.")
    except FileNotFoundError:
        print("ERROR: courses.csv not found in the project folder.")
        # if file is missing, we can still show menu, but nothing will print

    while True:
        print_menu()
        choice = input("Enter choice (1-5): ").strip()

        if choice == "1":
            # Print all classes
            schedule.print_all()

        elif choice == "2":
            # Search by subject
            subject = input("Enter subject (e.g. BIO, MDE): ")
            results = schedule.find_by_subject(subject)
            schedule.print_list(results)

        elif choice == "3":
            # Search by subject and catalog
            subject = input("Enter subject (e.g. BIO, MDE): ")
            catalog = input("Enter catalog number (e.g. 141): ")
            results = schedule.find_by_subject_catalog(subject, catalog)
            schedule.print_list(results)

        elif choice == "4":
            # Search by instructor last name
            last_name = input("Enter instructor last name (e.g. Abrahams): ")
            results = schedule.find_by_instructor_last_name(last_name)
            schedule.print_list(results)

        elif choice == "5":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
