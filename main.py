# Vending Machine Project
# Programming Project #2

class Beverage:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display(self):
        return f"{self.name} - ${self.price:.2f}"


class VendingMachine:
    def __init__(self):
        self.beverages = {
            1: Beverage("Coke", 1.50),
            2: Beverage("Pepsi", 1.25),
            3: Beverage("Water", 1.00),
            4: Beverage("Sprite", 1.50),
            5: Beverage("Orange Juice", 2.00),
            6: Beverage("Coffee", 1.75)
        }

    def show_menu(self):
        print("\n===== VENDING MACHINE =====")
        for number, beverage in self.beverages.items():
            print(f"{number}. {beverage.display()}")

    def vend(self):
        while True:
            self.show_menu()

            try:
                choice = int(input("Select a beverage (1-6): "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

            if choice not in self.beverages:
                print("That selection is not available.")
                continue

            selected = self.beverages[choice]
            print(f"You selected {selected.name}.")

            money_inserted = 0.0

            while money_inserted < selected.price:
                try:
                    amount = float(input(f"Insert money (${selected.price - money_inserted:.2f} remaining): "))
                    if amount <= 0:
                        print("Please insert a valid amount.")
                        continue
                    money_inserted += amount
                except ValueError:
                    print("Invalid amount.")
                    continue

            change = money_inserted - selected.price
            print(f"Dispensing {selected.name}... Enjoy!")

            if change > 0:
                print(f"Your change is ${change:.2f}")

            print("Thank you for using the vending machine!\n")


machine = VendingMachine()
machine.vend()