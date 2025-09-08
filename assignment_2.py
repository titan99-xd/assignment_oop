class Listing:
    def __init__(self, address: str, price: float, square_feet: int, bedrooms: int, bathrooms: int):
        self.__address = address
        self.__price = price
        self.__square_feet = square_feet
        self.__bedrooms = bedrooms
        self.__bathrooms = bathrooms

    # Getter and Setter for address
    @property
    def address(self):
        return self.__address

    @address.setter
    def address(self, value):
        if not value:
            raise ValueError("Address cannot be empty.")
        self.__address = value

    # Getter and Setter for price
    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be positive.")
        self.__price = value

    # Getter only for square_feet, bedrooms, bathrooms
    @property
    def square_feet(self):
        return self.__square_feet

    @property
    def bedrooms(self):
        return self.__bedrooms

    @property
    def bathrooms(self):
        return self.__bathrooms

    def display_info(self):
        return (
            f"Address: {self.__address}\n"
            f"Price: €{self.__price:,.2f}\n"
            f"Size: {self.__square_feet} sq ft\n"
            f"Bedrooms: {self.__bedrooms}\n"
            f"Bathrooms: {self.__bathrooms}\n"
        )


def print_all(listings):
    if not listings:
        print("No listings available.")
    else:
        for idx, listing in enumerate(listings, start=1):
            print(f"[{idx}] {listing.address} - €{listing.price:,.2f}")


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
            print(f"You purchased: {bought.address} for €{bought.price:,.2f}")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")


def create_listing(listings):
    try:
        address = input("Enter address: ")
        price = float(input("Enter price: "))
        sqft = int(input("Enter square feet: "))
        beds = int(input("Enter bedrooms: "))
        baths = int(input("Enter bathrooms: "))
        listings.append(Listing(address, price, sqft, beds, baths))
        print("Listing created successfully!")
    except ValueError:
        print("Invalid input. Could not create listing.")


def main():
    listings = [
        Listing("123 Main St", 250000, 1800, 3, 2),
        Listing("456 Oak Ave", 325000, 2200, 4, 3),
    ]

    while True:
        print("\n--- House Listings Menu ---")
        print("1. Print all listings")
        print("2. Print one listing")
        print("3. Purchase a house")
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
