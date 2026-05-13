class Car:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price

    def show_info(self):
        print(f"{self.brand} {self.model} {self.year} - {self.price} eur.")

    def is_expensive(self):
        return self.price > 20000
    
    def car_age(self):
        return 2026 - self.year
        
    def to_dict(self):
        return {
            "brand": self.brand,
            "model": self.model,
            "year": self.year,
            "price": self.price
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            data["brand"],
            data["model"],
            data["year"],
            data["price"]
        )