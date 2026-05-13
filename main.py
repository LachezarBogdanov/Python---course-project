from models import Car

cars = []

while True:
    print("\n======= CAR DEALERSHIP ======")
    print("1. Добави кола")
    print("2. Покажи всички коли")
    print("3. Скъпи коли")
    print("4. Сортирай по цена")
    print("5. Изход")

    choise = input("Избери опция: ")

    if choise == "1":
        brand = input("Марка: ")
        model = input("Модел: ")

        try:
            year = int(input("Година: "))
            price = float(input("Цена: "))
        except ValueError:
            print("Невалидни данни!")
            continue

        car = Car(brand, model, year, price)
        cars.append(car)

        print("Колата е добавена успешно!")

    elif choise == "2":
        if len(cars) == 0:
            print("Няма добавени коли.")
        else:
            for car in cars:
                car.show_info()

    elif choise == "3":
        expensive_cars = []

        for car in cars:
            if car.is_expensive():
                expensive_cars.append(car)

        if len(expensive_cars) == 0:
            print("Няма скъпи коли.")
        else:
            print("\nСкъпи коли")
            for car in expensive_cars:
                car.show_info()

    elif choise == "4":
        sorted_cars = sorted(cars, key=lambda x: x.price)

        print("\nКоли сортирани по цена:")
        for car in sorted_cars:
            car.show_info()

    elif choise == "5":
        print("Изход от програмата...")
        break

    else:
        print("Невалиден избор!")