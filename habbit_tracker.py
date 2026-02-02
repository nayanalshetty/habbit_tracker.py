import datetime

def add_habit():
    habit = input("Enter new habit: ")
    with open("habits.txt", "a") as file:
        file.write(habit + "\n")
    print("✅ Habit added successfully")

def view_habits():
    try:
        with open("habits.txt", "r") as file:
            habits = file.readlines()
        print("\n📋 Your Habits:")
        for i, habit in enumerate(habits, start=1):
            print(f"{i}. {habit.strip()}")
    except FileNotFoundError:
        print("No habits found. Add some first.")

def mark_done():
    view_habits()
    choice = int(input("Enter habit number completed today: "))
    today = datetime.date.today()

    with open("progress.txt", "a") as file:
        file.write(f"Habit {choice} completed on {today}\n")
    print("🎉 Habit marked as done!")

while True:
    print("\n🌱 DAILY HABIT TRACKER")
    print("1. Add Habit")
    print("2. View Habits")
    print("3. Mark Habit as Done")
    print("4. Exit")

    option = input("Choose an option: ")

    if option == "1":
        add_habit()
    elif option == "2":
        view_habits()
    elif option == "3":
        mark_done()
    elif option == "4":
        print("Goodbye! Stay consistent 💪")
        break
    else:
        print("❌ Invalid choice")
