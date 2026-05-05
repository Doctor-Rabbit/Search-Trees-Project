"""Console menu for the Course Schedule Trees Project."""

from pathlib import Path

from schedule import CourseSchedule

DATA_FILE = Path(__file__).with_name("courses_2023.csv")


def build_schedules(csv_path: Path) -> tuple[CourseSchedule, CourseSchedule]:
    """Load the same CSV data into both tree-backed schedules."""
    bst_schedule = CourseSchedule("bst")
    avl_schedule = CourseSchedule("avl")
    bst_schedule.load_csv(str(csv_path))
    avl_schedule.load_csv(str(csv_path))
    return bst_schedule, avl_schedule


def choose_schedule(bst_schedule: CourseSchedule, avl_schedule: CourseSchedule) -> CourseSchedule:
    """Let the user choose which backend to search/display."""
    choice = input("Use which tree? (B)ST or (A)VL: ").strip().lower()
    return avl_schedule if choice.startswith("a") else bst_schedule


def print_items(items, limit: int = 25) -> None:
    """Print a limited number of schedule item summaries."""
    count = 0
    for count, item in enumerate(items, start=1):
        if count > limit:
            print(f"...showing first {limit} records only.")
            break
        print(item.summary())
    if count == 0:
        print("No matching records found.")


def display_menu() -> None:
    """Print menu options."""
    print("\nCourse Schedule Trees Menu")
    print("1. Search for a course by full key")
    print("2. List courses by subject")
    print("3. Display all courses in sorted order")
    print("4. Display BST and AVL tree heights")
    print("5. Display record counts")
    print("0. Exit")


def main() -> None:
    """Run the menu-driven application."""
    if not DATA_FILE.exists():
        print(f"Data file not found: {DATA_FILE}")
        return

    bst_schedule, avl_schedule = build_schedules(DATA_FILE)
    print("Course schedule data loaded into BST and AVL trees.")

    while True:
        display_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            schedule = choose_schedule(bst_schedule, avl_schedule)
            key = input("Enter key, example AIR-154-01HL-24301: ").strip()
            item = schedule.search(key)
            print(item.detailed() if item else "Course not found.")

        elif choice == "2":
            schedule = choose_schedule(bst_schedule, avl_schedule)
            subject = input("Enter subject code, example AIR: ").strip()
            print_items(schedule.search_by_subject(subject))

        elif choice == "3":
            schedule = choose_schedule(bst_schedule, avl_schedule)
            print_items(schedule.all_items())

        elif choice == "4":
            print(f"BST height: {bst_schedule.height()}")
            print(f"AVL height: {avl_schedule.height()}")
            if bst_schedule.height() > avl_schedule.height():
                print("The AVL tree is shorter because rotations keep it balanced.")
            else:
                print("The heights are equal or close for this insertion order.")

        elif choice == "5":
            print(f"BST unique records: {bst_schedule.size()}")
            print(f"AVL unique records: {avl_schedule.size()}")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
