from models import WeightTracker

tracker = WeightTracker()

while True:
    print("\n1. Добави тегло")
    print("2. Покажи прогрес")
    print("3. Покажи графика")
    print("4. BMI калкулатор")
    print("5. Изход")

    choice = input("Избор: ")

    if choice == "1":
        weight = float(input("Въведи тегло: "))
        tracker.add_weight(weight)

    elif choice == "2":
        print(tracker.get_status())

    elif choice == "3":
        tracker.show_graph()

    elif choice == "4":
        height = float(input("Въведи височина (в метри, напр. 1.75): "))
        bmi = tracker.calculate_bmi(height)
        if bmi:
            print(f"Твоето BMI е: {bmi}")
        else:
            print("Няма въведено тегло")

    elif choice == "5":
        break

    else:
        print("Невалиден избор")