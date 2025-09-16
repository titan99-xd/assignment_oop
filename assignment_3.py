from datetime import date


class Listing:
    def __init__(self, title: str, price: float):
        self.title = title
        self.price = price

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        if not value:
            raise ValueError("Title cannot be empty.")
        self.__title = value

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive.")
        self.__price = value

    def display_info(self):
        return f"{self.title} - €{self.price:,.2f}"


class HouseListing(Listing):
    def __init__(self, title, price, address, square_feet, bedrooms, bathrooms):
        super().__init__(title, price)
        self.address = address
        self.square_feet = square_feet
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms

    def display_info(self):
        return (
            f"[HOUSE] {self.title}\n"
            f"Address: {self.address}\n"
            f"Price: €{self.price:,.2f}\n"
            f"Size: {self.square_feet} sq ft\n"
            f"Bedrooms: {self.bedrooms}\n"
            f"Bathrooms: {self.bathrooms}\n"
        )


class FurnitureListing(Listing):
    def __init__(self, title, price, material, dimensions, weight):
        super().__init__(title, price)
        self.material = material
        self.dimensions = dimensions  # tuple (width, height, depth)
        self.weight = weight

    def display_info(self):
        w, h, d = self.dimensions
        return (
            f"[FURNITURE] {self.title}\n"
            f"Material: {self.material}\n"
            f"Dimensions: {w}x{h}x{d} cm\n"
            f"Weight: {self.weight} kg\n"
            f"Price: €{self.price:,.2f}\n"
        )


class PerishableListing(Listing):
    def __init__(self, title, price, expiration_date: date, storage_instructions, quantity):
        super().__init__(title, price)
        self.expiration_date = expiration_date
        self.storage_instructions = storage_instructions
        self.quantity = quantity

    def display_info(self):
        return (
            f"[PERISHABLE] {self.title}\n"
            f"Quantity: {self.quantity}\n"
            f"Expires on: {self.expiration_date}\n"
            f"Storage: {self.storage_instructions}\n"
            f"Price: €{self.price:,.2f}\n"
        )


# ---------- CLI FUNCTIONS ----------

def print_all(listings):
    if not listings:
        print("No listings available.")
    else:
        for idx, listing in enumerate(listings, start=1):
            print(f"[{idx}] {listing.title} - €{listing.price:,.2f}")


def print_one(listings):
    if not listings:
        print("No listings available.")
        return
    try:
        idx = int(input("Enter listing number: ")) - 1
        if 0 <= idx < len(listings):
            print(listings[idx].display_info())
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")


def purchase(listings):
    if not listings:
        print("No listings available.")
        return
    try:
        idx = int(input("Enter listing number to purchase: ")) - 1
        if 0 <= idx < len(listings):
            bought = listings.pop(idx)
            print(f"You purchased: {bought.title} for €{bought.price:,.2f}")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")


def create_listing(listings):
    print("\n--- Create Listing ---")
    print("1. House")
    print("2. Furniture")
    print("3. Perishable")

    choice = input("Select type: ")

    try:
        if choice == "1":
            title = input("Enter title: ")
            price = float(input("Enter price: "))
            address = input("Enter address: ")
            sqft = int(input("Enter square feet: "))
            beds = int(input("Enter bedrooms: "))
            baths = int(input("Enter bathrooms: "))
            listings.append(HouseListing(
                title, price, address, sqft, beds, baths))

        elif choice == "2":
            title = input("Enter title: ")
            price = float(input("Enter price: "))
            material = input("Enter material: ")
            w = int(input("Enter width (cm): "))
            h = int(input("Enter height (cm): "))
            d = int(input("Enter depth (cm): "))
            weight = float(input("Enter weight (kg): "))
            listings.append(FurnitureListing(
                title, price, material, (w, h, d), weight))

        elif choice == "3":
            title = input("Enter title: ")
            price = float(input("Enter price: "))
            quantity = input("Enter quantity: ")
            year = int(input("Enter expiration year: "))
            month = int(input("Enter expiration month: "))
            day = int(input("Enter expiration day: "))
            storage = input("Enter storage instructions: ")
            listings.append(PerishableListing(
                title, price, date(year, month, day), storage, quantity))

        else:
            print("Invalid choice.")
            return

        print("Listing created successfully!")
    except ValueError:
        print("Invalid input. Could not create listing.")


# ---------- MAIN ----------

def main():
    listings = [
        HouseListing("Cozy Cottage", 250000, "123 Main St", 1800, 3, 2),
        FurnitureListing("Oak Dining Table", 750, "Wood", (200, 75, 100), 80),
        PerishableListing("Milk Carton", 1.50, date(
            2025, 9, 20), "Keep refrigerated", "1L"),
    ]

    while True:
        print("\n--- Listings Menu ---")
        print("1. Print all listings")
        print("2. Print one listing")
        print("3. Purchase a listing")
        print("4. Create a new listing")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            print_all(listings)
        elif choice == "2":
            print_one(listings)
        elif choice == "3":
            purchase(listings)
        elif choice == "4":
            create_listing(listings)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
