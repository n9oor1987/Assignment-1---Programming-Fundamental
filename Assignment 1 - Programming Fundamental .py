class Customer:
    def __init__(self, name, phone, customer_id):
        self._name = name
        self._phone = phone
        self._customer_id = customer_id

    # Getters
    def get_name(self):
        return self._name
    def get_phone(self):
        return self._phone
    def get_customer_id(self):
        return self._customer_id

    # Setters
    def set_name(self, name):
        self._name = name
    def set_phone(self, phone):
        self._phone = phone


class Vehicle:
    def __init__(self, v_type, color, year, v_id):
        self._v_type = v_type
        self._color = color
        self._year = year
        self._v_id = v_id

    def get_details(self):
        return f"{self._v_type} ({self._year}), {self._color}, ID: {self._v_id}"


class Service:
    def __init__(self, name, price, quantity=1):
        self._name = name
        self._price = price
        self._quantity = quantity

    def calculate_cost(self):
        return self._price * self._quantity

    def get_details(self):
        return f"{self._name} x{self._quantity} = {self.calculate_cost()} AED"


class Bill:
    def __init__(self, customer, vehicle):
        self._customer = customer
        self._vehicle = vehicle
        self._services = []
        self._tax = 0.0
        self._discount = 0.0
        self._total = 0.0

    def add_service(self, service):
        self._services.append(service)

    def calculate_bill(self):
        subtotal = sum(s.calculate_cost() for s in self._services)
        self._tax = subtotal * 0.05  # 5% VAT
        self._discount = 11.5        # Sample discount
        self._total = subtotal + self._tax - self._discount
        return subtotal, self._tax, self._discount, self._total

    def print_receipt(self):
        subtotal, tax, discount, total = self.calculate_bill()
        print("------ Garage Receipt ------")
        print(f"Customer: {self._customer.get_name()} ({self._customer.get_phone()})")
        print(f"Vehicle: {self._vehicle.get_details()}")
        print("\nServices:")
        for s in self._services:
            print(" - " + s.get_details())
        print(f"\nSubtotal: {subtotal:.2f} AED")
        print(f"Taxes: {tax:.2f} AED")
        print(f"Discount: {discount:.2f} AED")
        print(f"Final Amount: {total:.2f} AED")


# ---------- Main Program ----------
if __name__ == "__main__":
    # Create customer and vehicle
    cust = Customer("James W. Jones", "816-897-9862", "CUST01")
    veh = Vehicle("Nissan Altima", "Silver", 2014, "AD-89034")

    # Create services
    s1 = Service("Diagnostics", 15)
    s2 = Service("Oil Replacement", 120)
    s3 = Service("Oil Filter Parts", 35)
    s4 = Service("Tire Replacement (2)", 100)
    s5 = Service("Tire (2)", 160)

    # Generate bill
    bill = Bill(cust, veh)
    bill.add_service(s1)
    bill.add_service(s2)
    bill.add_service(s3)
    bill.add_service(s4)
    bill.add_service(s5)

    # Print receipt
    bill.print_receipt()
