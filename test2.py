import time
# --------------------------------------------------------------
# In-Memory Data
# --------------------------------------------------------------

MESS_MENU = [
    ("Monday", "Breakfast", "Poha, Tea, Banana"),
    ("Monday", "Lunch", "Dal, Rice, Mixed Veg, Roti"),
    ("Monday", "Dinner", "Paneer Butter Masala, Jeera Rice, Roti"),

    ("Tuesday", "Breakfast", "Idli, Sambar, Coconut Chutney"),
    ("Tuesday", "Lunch", "Rajma, Rice, Salad, Roti"),
    ("Tuesday", "Dinner", "Aloo Gobi, Dal, Rice, Roti"),

    ("Wednesday", "Breakfast", "Paratha, Curd, Pickle"),
    ("Wednesday", "Lunch", "Chole, Bhature, Salad"),
    ("Wednesday", "Dinner", "Vegetable Biryani, Raita"),

    ("Thursday", "Breakfast", "Upma, Tea"),
    ("Thursday", "Lunch", "Paneer Bhurji, Rice, Roti"),
    ("Thursday", "Dinner", "Mix Veg, Dal, Rice, Roti"),

    ("Friday", "Breakfast", "Bread Omelette, Juice"),
    ("Friday", "Lunch", "Sambar, Rice, Vegetable Curry, Roti"),
    ("Friday", "Dinner", "Fish Curry (Veg Option Available), Rice, Roti"),

    ("Saturday", "Breakfast", "Puri, Aloo Sabzi, Tea"),
    ("Saturday", "Lunch", "Matar Paneer, Rice, Roti"),
    ("Saturday", "Dinner", "Pasta, Garlic Bread, Salad"),

    ("Sunday", "Breakfast", "Masala Dosa, Chutney, Sambar"),
    ("Sunday", "Lunch", "Special Thali: 4 Items, Rice, Roti"),
    ("Sunday", "Dinner", "Chef Special Surprise"),
]

FEEDBACK = []
NEXT_FEEDBACK_ID = 1


# --------------------------------------------------------------
# Helper Functions
# --------------------------------------------------------------

def list_days():
    week_order = [
        "Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"
    ]
    days_in_menu = {d for (d, m, i) in MESS_MENU}
    return [d for d in week_order if d in days_in_menu]


def choose_menu():
    """User picks a day and meal; returns menu_id"""
    days = list_days()

    print("\nAvailable Days:")
    for i, d in enumerate(days, start=1):
        print(f"{i}. {d}")

    try:
        dchoice = int(input("\nSelect day number: "))
        day = days[dchoice - 1]
    except:
        print("Invalid choice.")
        return None

    meals = ["Breakfast", "Lunch", "Dinner"]

    print("\nMeals:")
    for i, m in enumerate(meals, start=1):
        print(f"{i}. {m}")

    try:
        mchoice = int(input("\nSelect meal number: "))
        meal = meals[mchoice - 1]
    except:
        print("Invalid choice.")
        return None

    # Find matching menu
    for idx, (d, m, items) in enumerate(MESS_MENU, start=1):
        if d == day and m == meal:
            print("\n--------------------------------")
            print(f"{day} - {meal}")
            print("--------------------------------")
            print(items)
            print("--------------------------------")
            return idx  # menu_id

    print("Menu not found.")
    return None


def show_menu():
    """Only show menu without returning ID"""
    choose_menu()


def submit_feedback():
    """Ask user which day + meal they want to rate"""
    global NEXT_FEEDBACK_ID

    menu_id = choose_menu()
    if not menu_id:
        print("Cannot submit feedback. Invalid menu.")
        return

    print("\nRate the meal (1–5): ", end="")
    try:
        rating = int(input())
        if rating < 1 or rating > 5:
            raise ValueError
    except:
        print("Invalid rating.")
        return

    comment = input("Enter comment (optional): ")

    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")

    FEEDBACK.append({
        "id": NEXT_FEEDBACK_ID,
        "menu_id": menu_id,
        "rating": rating,
        "comment": comment,
        "timestamp": timestamp
    })

    NEXT_FEEDBACK_ID += 1
    print("Feedback submitted successfully!")


def view_feedback():
    if not FEEDBACK:
        print("\nNo feedback yet.")
        return

    print("\n------------------ FEEDBACK LIST ------------------")

    total = 0
    count = 0

    for fb in FEEDBACK:
        day, meal, _ = MESS_MENU[fb["menu_id"] - 1]
        print(f"\nID: {fb['id']}")
        print(f"Day: {day}")
        print(f"Meal: {meal}")
        print(f"Rating: {fb['rating']}")
        print(f"Comment: {fb['comment']}")
        print(f"Time: {fb['timestamp']}")
        print("------------------------------------------------")

        total += fb["rating"]
        count += 1

    avg = total / count
    print(f"\nAverage Rating: {avg:.2f}")


# --------------------------------------------------------------
# Main Menu (CLI)
# --------------------------------------------------------------

def main():
    while True:
        print("\n========== HOSTEL MESS SYSTEM ==========")
        print("1. Show Menu")
        print("2. Submit Feedback")
        print("3. View Feedback")
        print("4. Exit")

        choice = input("\nEnter choice: ")

        if choice == "1":
            show_menu()

        elif choice == "2":
            submit_feedback()

        elif choice == "3":
            view_feedback()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
