# klasa przedstawiajaca dodatki do pizzy
class Topping:
    # konstruktor pobierajacy nazwe i cene dodatku
    def __init__(self, name, price):
        self.name = name
        self.price = price

# klasa przesdstawiajaca pizze
class Pizza:
    # konstruktor pobierajacy nazwe i cene bazowa pizzy, inicjalizujacy liste dodatkow
    def __init__(self, name, base_price):
        self.name = name
        self.base_price = base_price
        self.toppings = []

    # metoda dodająca dodatek do pizzy
    def add_topping(self, topping):
        self.toppings.append(topping)

    # metoda obliczająca łączną cenę pizzy
    def calculate_price(self):
        total = self.base_price
        for topping in self.toppings:
            total += topping.price
        return total

    # metoda wypisująca szczegóły pizzy
    def display_pizza_info(self):
        print(f"- Pizza: {self.name} (Baza: {self.base_price} zł)")
        if len(self.toppings) > 0:
            print("  Dodatki:")
            for topping in self.toppings:
                print(f"    * {topping.name} (+{topping.price} zł)")
        print(f"  Suma za pizzę: {self.calculate_price()} zł\n")

# klasa przedstawiajaca zamowienie
class Order:
    # konstruktor pobierajacy nazwe klienta, inicjalizujacy liste pizz
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.pizzas = []

    # metoda dodajaca pizze do zamowienia
    def add_pizza(self, pizza):
        self.pizzas.append(pizza)

    # metoda obliczajaca koszt zamowienia
    def calculate_total_order(self):
        total = 0
        for pizza in self.pizzas:
            total += pizza.calculate_price()
        return total

    # metoda wyświetlająca podsumowanie zamowienia
    def display_order_summary(self):
        print(f"=== Podsumowanie zamówienia dla klienta: {self.customer_name} ===")
        for pizza in self.pizzas:
            pizza.display_pizza_info()
        print("==================================================")
        print(f"Całkowity koszt zamówienia: {self.calculate_total_order()} zł")

# blok główny
if __name__ == "__main__":
    # 1. tworzenie obiektów dodatków
    salami = Topping("Salami", 4.5)
    corn = Topping("Kukurydza", 3.0)
    ham = Topping("Szynka", 5.0)
    mushroom = Topping("Pieczarki", 4.0)

    # 2. tworzenie pierwzej pizzy
    pizza1 = Pizza("Margherita", 25.0)
    pizza1.add_topping(salami)
    pizza1.add_topping(corn)

    # 3. tworzenie drugiej pizzy
    pizza2 = Pizza("Pepperoni", 30.0)
    pizza2.add_topping(mushroom)
    pizza2.add_topping(ham)

    # 4. dodawanie pizz do zamowienia
    my_order = Order("Marcin Borowiecki")
    my_order.add_pizza(pizza1)
    my_order.add_pizza(pizza2)

    # 5. wyswietlanie zamowienia
    my_order.display_order_summary()