
# Node class represents one product in the linked list

class Node:
    def __init__(self, product_id, name, quantity, price):
        self.product_id = product_id
        self.name = name
        self.quantity = quantity
        self.price = price
        self.next = None


# LinkedList class manages all products

class LinkedList:
    def __init__(self):
        self.head = None

    # Add a new product at the end of the linked list
    def add_product(self, product_id, name, quantity, price):
        new_node = Node(product_id, name, quantity, price)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next is not None:
                temp = temp.next

            temp.next = new_node

        print("Product added:", name)

    # Search for a product using its ID
    def search_product(self, product_id):
        temp = self.head

        while temp is not None:
            if temp.product_id == product_id:
                print("Product Found!")
                print("ID:", temp.product_id)
                print("Name:", temp.name)
                print("Quantity:", temp.quantity)
                print("Price:", temp.price)
                return

            temp = temp.next

        print("Product not found.")

    # Update the quantity of a product
    def update_quantity(self, product_id, new_quantity):
        temp = self.head

        while temp is not None:
            if temp.product_id == product_id:
                temp.quantity = new_quantity
                print("Quantity updated successfully.")
                return

            temp = temp.next

        print("Product not found.")

    # Delete a product using its ID
    def delete_product(self, product_id):
        temp = self.head
        previous = None

        while temp is not None:
            if temp.product_id == product_id:

                # If the first node is to be deleted
                if previous is None:
                    self.head = temp.next

                # If a middle or last node is to be deleted
                else:
                    previous.next = temp.next

                print("Product deleted successfully.")
                return

            previous = temp
            temp = temp.next

        print("Product not found.")

    # Display all products
    def display_products(self):
        temp = self.head

        if temp is None:
            print("No products available.")
            return

        print("\nAll Products:")

        while temp is not None:
            print("ID:", temp.product_id)
            print("Name:", temp.name)
            print("Quantity:", temp.quantity)
            print("Price:", temp.price)
            print("-------------------")

            temp = temp.next

    # Find the product with the highest price
    def highest_price(self):
        if self.head is None:
            print("No products available.")
            return

        temp = self.head
        highest = temp

        while temp is not None:
            if temp.price > highest.price:
                highest = temp

            temp = temp.next

        print("\nProduct with Highest Price:")
        print("ID:", highest.product_id)
        print("Name:", highest.name)
        print("Price:", highest.price)

    # Display products having quantity below the given limit
    def low_stock(self, limit):
        temp = self.head
        found = False

        print("\nProducts Below Quantity Limit:")

        while temp is not None:
            if temp.quantity < limit:
                print("ID:", temp.product_id)
                print("Name:", temp.name)
                print("Quantity:", temp.quantity)
                found = True

            temp = temp.next

        if found is False:
            print("No products below the limit.")


# Main program

obj = LinkedList()

# Adding predefined products
obj.add_product(101, "Laptop", 5, 50000)
obj.add_product(102, "Mouse", 20, 500)
obj.add_product(103, "Keyboard", 3, 1000)
obj.add_product(104, "Monitor", 8, 12000)

# Display all products
obj.display_products()

# Search for a product
obj.search_product(102)

# Update product quantity
obj.update_quantity(103, 10)

# Delete a discontinued product
obj.delete_product(104)

# Find the highest-priced product
obj.highest_price()

# Display products with quantity below 6
obj.low_stock(6)

# Display the final linked list
print("\nFinal Product List:")
obj.display_products()
