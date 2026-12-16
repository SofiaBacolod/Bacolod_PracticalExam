from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, customer_name, food_item, quantity, unit_price):
        self.__customer_name = customer_name
        self.__food_item = food_item
        self.__quantity = quantity
        self.__unit_price = unit_price

    def get_customer_name(self):
        return self.__customer_name

    def get_food_item(self):
        return self.__food_item

    def get_quantity(self):
        return self.__quantity

    def get_unit_price(self):
        return self.__unit_price

    def get_total_amount(self):
        return self.__quantity * self.__unit_price

    def display_order(self):
        print("=====ORDER SUMMARY=====")
        print("Customer:", self.get_customer_name())
        print("Food Item:", self.get_food_item())
        print("Quantity:", self.get_quantity())
        print("Unit Price: PHP", self.get_unit_price())
        print("Total Amount: PHP", self.get_total_amount())

    @abstractmethod
    def process_payment(self):
        pass

class CashPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, cash_received):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.cash_received = cash_received

    def process_payment(self):
        total = self.get_total_amount()
        change = self.cash_received - total

        print("Payment Method: Cash")
        print("Cash Received: PHP", self.cash_received)
        print("Change: PHP", change)
        print("Payment successful!")

class GCashPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, reference_number):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.reference_number = reference_number

    def process_payment(self):
        print("Payment Method: GCash")
        print("GCash Reference Number:", self.reference_number)
        print("Payment successful!")

class CardPayment(Payment):
    def __init__(self, customer_name, food_item, quantity, unit_price, card_type):
        super().__init__(customer_name, food_item, quantity, unit_price)
        self.card_type = card_type

    def process_payment(self):
        print("Payment Method: Card")
        print("Card Type:", self.card_type)
        print("Payment successful!")

menu = {
    1: ("Chicken Burger", 120),
    2: ("Pepperoni Pizza", 250),
    3: ("Carbonara", 180)
}

print("================================")
print("FOOD ORDERING AND PAYMENT SYSTEM")
print("================================")

print("FOOD MENU")
print("1. Chicken Burger - PHP 120")
print("2. Pepperoni Pizza - PHP 250")
print("3. Carbonara - PHP 180")

orders = []

print("=====CASH ORDER=====")

customer_name = input("Enter customer name: ")

food_choice = int(input("Select food item (1-3): "))
while food_choice not in menu:
    print("Invalid food selection.")
    food_choice = int(input("Select food item (1-3): "))

quantity = int(input("Enter quantity: "))
while quantity <= 0:
    print("Quantity must be greater than zero.")
    quantity = int(input("Enter quantity: "))

food_item, unit_price = menu[food_choice]
total = quantity * unit_price

print("Total Amount: PHP", total)

cash_received = float(input("Enter cash received: "))
while cash_received < total:
    print("Insufficient cash. Please enter an amount equal to or greater than the total.")
    cash_received = float(input("Enter cash received: "))

cash_order = CashPayment(
    customer_name, food_item, quantity, unit_price, cash_received
)

orders.append(cash_order)


print("=====GCASH ORDER=====")

customer_name = input("Enter customer name: ")

food_choice = int(input("Select food item (1-3): "))
while food_choice not in menu:
    print("Invalid food selection.")
    food_choice = int(input("Select food item (1-3): "))

quantity = int(input("Enter quantity: "))
while quantity <= 0:
    print("Quantity must be greater than zero.")
    quantity = int(input("Enter quantity: "))

food_item, unit_price = menu[food_choice]
total = quantity * unit_price

print("Total Amount: PHP", total)

reference_number = input("Enter GCash reference number: ")

gcash_order = GCashPayment(
    customer_name, food_item, quantity, unit_price, reference_number
)

orders.append(gcash_order)


print("=====CARD ORDER=====")

customer_name = input("Enter customer name: ")

food_choice = int(input("Select food item (1-3): "))
while food_choice not in menu:
    print("Invalid food selection.")
    food_choice = int(input("Select food item (1-3): "))

quantity = int(input("Enter quantity: "))
while quantity <= 0:
    print("Quantity must be greater than zero.")
    quantity = int(input("Enter quantity: "))

food_item, unit_price = menu[food_choice]
total = quantity * unit_price

print("Total Amount: PHP", total)

card_type = input("Enter card type (Visa/Mastercard): ")

card_order = CardPayment(
    customer_name, food_item, quantity, unit_price, card_type
)

orders.append(card_order)

print("==============")
print("ORDER SUMMARY")
print("==============")

for order in orders:
    order.display_order()
    order.process_payment()

print("================")
print("END OF PROGRAM")
print("================")
