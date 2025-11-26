#Inventory Management System:
class InventoryItem:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def update_quantity(self, amount):
        self.quantity += amount

    def update_price(self, new_price):
        self.price = new_price

    def __str__(self):
        return f"Item: {self.name}, Quantity: {self.quantity}, Price: {self.price:.2f}"

class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity, price):
        if name in self.items:
            self.items[name].update_quantity(quantity)
            print(f"\nQuantity of {name} updated by {quantity}.\n")
        else:
            self.items[name] = InventoryItem(name, quantity, price)      
            print(f"\n{quantity} {name} added in the inventory.\n")
        

    def remove_item(self, name, quantity):
        if name in self.items:
            self.items[name].update_quantity(-quantity)
            if self.items[name].quantity <= 0:
                del self.items[name]
                print(f"\n{name} removed completely from the inventory.\n")   
            else:        
                print(f"\nRemoved {quantity} {name}.\n")
        else:
            print(f"\n{name} not found in inventory.\n")

    def update_item_price(self, name, new_price):
        if name in self.items:
            self.items[name].update_price(new_price)
            print(f"\nPrice of {name} updated to {new_price:.2f}.\n")
        else:
            print(f"\n{name} not found in inventory.\n")

    def display_inventory(self):
        if not self.items:
            print("\nInventory is empty.\n")
            return
        for index, item in enumerate(self.items.values()):
            print(f"{index + 1}. {item}")

    def low_inventory_items(self):
        if not self.items:
            print("\nInventory is empty.\n")
            return
        try:
            threshold = int(input("Enter low inventory threshold: "))
        except ValueError:
            print("\nInvalid input. Please enter a numeric value for the threshold.\n")
            return
        print(f"\nItems with quantity less than {threshold}:")
        low_items = [item for item in self.items.values() if item.quantity < threshold]
        if not low_items:
            print(f"\nNo items found with quantity less than {threshold}.\n")
            return
        for index, item in enumerate(low_items):
            print(f"{index + 1}. {item}")


if __name__ == "__main__":

    inventory = Inventory()
    while True:
        print("\nInventory Management System")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Update Item Price")
        print("4. Display Inventory")
        print("5. Display Low Inventory Items")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter item name: ")
            name = name.strip()
            if not name:
                print("\nItem name cannot be empty.\n")
                continue
            try:
                quantity = int(input("Enter quantity: "))
                if quantity < 0:
                    print("\nQuantity cannot be negative.\n")
                    continue
                price = float(input("Enter price: "))
                if price < 0:
                    print("\nPrice cannot be negative.\n")
                    continue
                inventory.add_item(name, quantity, price)
            except ValueError:
                print("\nInvalid input. Please enter numeric values for quantity and price.\n")

        elif choice == '2':
            name = input("Enter item name: ")
            name = name.strip()
            if not name:
                print("\nItem name cannot be empty.\n")
                continue
            try:
                quantity = int(input("Enter quantity to remove: "))
                inventory.remove_item(name, quantity)
            except ValueError:
                print("\nInvalid input. Please enter a numeric value for quantity.\n")

        elif choice == '3':
            name = input("Enter item name: ")
            name = name.strip()
            if not name:
                print("\nItem name cannot be empty.\n")
                continue
            try:
                new_price = float(input("Enter new price: "))
                if new_price < 0:
                    print("\nPrice cannot be negative.\n")
                    continue
                inventory.update_item_price(name, new_price)
            except ValueError:
                print("\nInvalid input. Please enter a numeric value for price.\n")

        elif choice == '4':
            print("\nCurrent Inventory:")
            inventory.display_inventory()

        elif choice == '5':
            inventory.low_inventory_items()

        elif choice == '6':
            print("\nExiting Inventory Management System.")
            break

        else:
            print("\nInvalid choice. Please try again.")

