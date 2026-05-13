import json
from models import Car

FILE_NAME = "cars.json"

cars = []


def load_cars():
    global cars
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            cars = [Car.from_dict(car) for car in data]
    except FileNotFoundError:
        cars = []


def save_cars():
    with open(FILE_NAME, "w") as f:
        json.dump([car.to_dict() for car in cars], f, indent=4)


def show_cars():
    if not cars:
        print("Няма коли.")
        return

    for i, car in enumerate(cars):
        print(f"{i}. ", end="")
        car.show_info()


def search_by_brand():
    brand = input("Въведи марка за търсене: ").lower()

    found = [car for car in cars if car.brand.lower() == brand]

    if not found:
        print("Няма намерени коли.")
    else:
        for car in found:
            car.show_info()


def delete_car():
    show_cars()

    try:
        index = int(input("Въведи индекс за изтриване: "))

        if 0 <= index < len(cars):
            removed = cars.pop(index)
            print("Изтрита кола:")
            removed.show_info()
        else:
            print("Невалиден индекс!")

    except ValueError:
        print("Грешен вход!")


load_cars()

while True:
    print("\n===== CAR DEALERSHIP =====")
    print("1. Добави кола")
    print("2. Покажи всички")
    print("3. Търсене по марка")
    print("4. Изтриване на кола")
    print("5. Сортиране по цена")
    print("6. Изход")

    choice = input("Избор: ")

    if choice == "1":
        brand = input("Марка: ")
        model = input("Модел: ")

        try:
            year = int(input("Година: "))
            price = float(input("Цена: "))
        except ValueError:
            print("Грешни данни!")
            continue

        cars.append(Car(brand, model, year, price))
        save_cars()
        print("Добавено успешно!")

    elif choice == "2":
        show_cars()

    elif choice == "3":
        search_by_brand()

    elif choice == "4":
        delete_car()
        save_cars()

    elif choice == "5":
        cars.sort(key=lambda x: x.price)
        print("Сортирано!")
        show_cars()

    elif choice == "6":
        save_cars()
        print("Изход...")
        break

    else:
        print("Невалиден избор!")