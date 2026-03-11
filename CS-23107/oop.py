import re
import sys
from datetime import datetime
from abc import ABC,abstractmethod
from tabulate import tabulate
class User(ABC):
    """
        An abstract base class representing a user in the system.

        This class handles the loading of user accounts from a file and defines the basic
        interface for user interactions through the abstract methods `login` and `menu`.

        Attributes:
            accounts (dict): A dictionary of user accounts where the key is the password and the value is the username.

        Methods:
            load_accounts():
                Loads user accounts from the 'user_accounts.txt' file into the `accounts` dictionary.

            login():
                Abstract method that must be implemented by subclasses for the login functionality.

            menu():
                Abstract method that must be implemented by subclasses to define the user menu options.
        """
    def __init__(self):
        """
               Initializes a new User instance by loading accounts from the file.

               Sets the `accounts` attribute to a dictionary of user accounts loaded from the 'user_accounts.txt' file.
               """
        self.accounts = self.load_accounts()

    @staticmethod
    def load_accounts():
        """
               Loads user accounts from the 'user_accounts.txt' file and returns them as a dictionary.

               Reads the accounts file line by line, splits each line into username and password,
               and adds them to the `accounts` dictionary.

               Returns:
                   dict: A dictionary where the keys are passwords and the values are usernames.

               Raises:
                   FileNotFoundError: If the 'user_accounts.txt' file does not exist.
                   Exception: If any other error occurs during file reading.
               """
        accounts = {}
        try:
            with open("user_accounts.txt", "r") as f:
                one_data = f.readlines()
                for i in one_data:
                    data = i.split()
                    accounts[data[1]] = str(data[0])
        except FileNotFoundError:
            print("No accounts found. Please create a new account.")
        except Exception as e:
            print(f"An error occurred while loading accounts: {e}")
        return accounts

    @abstractmethod
    def login(self):
        """
                Abstract method to handle user login functionality.

                This method must be implemented by subclasses to provide the actual login process for the user.
                """
        pass

    @abstractmethod
    def menu(self):
        """
                Abstract method to display the user menu.

                This method must be implemented by subclasses to define the menu options and actions available to the user.
                """
        pass
class Customer(User):
    """
       A class representing a customer in the shopping system.

       Inherits from the `User` class and provides functionality specific to customer interactions such as
       creating an account, logging in, managing a shopping cart, and leaving reviews.

       Attributes:
           c_name (str): The name of the customer.
           shopping_cart (ShoppingCart): An instance of `ShoppingCart` associated with the customer.

       Methods:
           create_account():
               Prompts the user to enter a strong password and creates a new account if the password meets the requirements.

           login():
               Handles the login process for the customer by verifying the password.

           menu():
               Displays the main menu for the customer and handles interactions based on user choices.

           customer_review():
               Prompts the user to rate the shopping center and leave a review.

           load_reviews():
               Static method that loads and displays customer reviews from the 'reviews.txt' file.

           __eq__(self, other):
               Compares two `Customer` instances for equality based on the customer's name and accounts.

           __str__(self):
               Returns a string representation of the `Customer` instance including the customer's name and account details.
       """
    def __init__(self, c_name):
        """
               Initializes a new `Customer` instance.

               Args:
                   c_name (str): The name of the customer.
               """
        super().__init__()
        self.c_name = c_name
        self.shopping_cart = ShoppingCart(self.c_name)

    def create_account(self):
        """
               Prompts the user to enter a strong password and creates a new account if the password meets the requirements.

               Continuously prompts the user until a valid password is entered or the account is created successfully.

               Raises:
                   Exception: If an error occurs while writing to the account files."""
        while True:
            self.password = input(
                "Enter a Strong password containing an alphabet, digit, and special character\nNote: **Password length should be greater than '7'**: ")
            if len(self.password) <= 7 or not re.search(r'[A-Za-z]', self.password) or not re.search(r'\d',
                                                                                                     self.password) or not re.search(
                    r'[@$!%*?&]', self.password):
                print(
                    "Your Password is not meeting the requirements!! Try to enter a strong password for your account safety.")
            elif self.password in self.accounts:
                print("This Password already exists. Try to enter a new password.")
            else:
                self.accounts[self.password] = str(self.c_name)
                try:
                    with open("user_accounts.txt", "a") as f:
                        f.write(f"{self.c_name} {self.password}\n")
                    with open(f"{self.c_name}_history.txt", "a") as history_file:
                        pass
                    print("Account Created Successfully")
                except Exception as e:
                    print(f"An error occurred while creating the account: {e}")
                break

    def login(self):
        """
        Handles the login process for the customer by verifying the password.

        Continuously prompts the user for their password until a correct password is provided or the user chooses to return to the main menu.

        Returns:
            None: Exits the login loop or returns to the main menu.
        """
        # self.c_name = input("Enter Name: ")
        while True:
            self.c_password = input("Enter Password or press 1 to return to main menu: ")
            if self.c_password == "1":
                return  # Return to the main menu or previous menu

            if self.c_password not in self.accounts:
                print("It seems you are new!! 'Create your account first'")
                return
            elif self.accounts[self.c_password] == self.c_name:
                print(f"\nWelcome {self.c_name}! You have successfully logged in.")
                print("=" * 40)  # Print a separator line for clarity
                self.menu()
                break
            else:
                print("Invalid name or password. Please try again.")

    def menu(self):
        """
                Displays the main menu for the customer and handles interactions based on user choices.

                Provides options for viewing products, managing the shopping cart, checking out, viewing order history, leaving reviews, and logging out.

                Raises:
                    ValueError: If the input for choices is not a valid integer.
                    Exception: If an error occurs during the execution of menu options.
                """
        while True:
            print(
                "\n1. View Products\n"
                "2. Add to Cart\n"
                "3. View Cart\n"
                "4. Delete from Cart\n"
                "5. Clear Cart\n"
                "6. Checkout\n"
                "7. View Order History\n"
                "8. Leave a Review\n"
                "9. Logout\n"
                "10. Exit"
            )
            try:
                choice = int(input("\nChoose an option (1-10): "))
                if choice == 1:
                    Product().view_products()
                elif choice == 2:
                    while True:
                        try:
                            product_id = int(input("Enter product ID (or 0 to go back): "))
                            if product_id == 0:
                                break  # Go back to the menu
                            quantity = int(input("Enter quantity: "))
                            self.shopping_cart.add_to_cart(str(product_id), quantity)
                            cont = input("Enter 'y' to add another product or any key to return: ")
                            if cont.lower() != "y":
                                break
                        except ValueError:
                            print("Please enter a valid integer.")
                elif choice == 3:
                    self.shopping_cart.view_cart()
                elif choice == 4:
                    try:
                        product_id = int(input("Enter product ID (or 0 to go back): "))
                        if product_id == 0:
                            continue  # Go back to the menu
                        self.shopping_cart.delete_from_cart(str(product_id))
                    except ValueError:
                        print("Please enter a valid integer.")
                elif choice == 5:
                    self.shopping_cart.clear_cart()
                elif choice == 6:
                    if self.shopping_cart.cart:
                        if Order(self.shopping_cart.user_id).checkout(self.shopping_cart.cart):
                            # Only clear cart if checkout was successful
                            self.shopping_cart.cart.clear()
                            self.customer_review()
                    else:
                        print("Your cart is empty. Add products before checkout.")
                elif choice == 7:
                    Order(self.shopping_cart.user_id).history()
                elif choice == 8:
                    self.customer_review()
                elif choice == 9:
                    print("Logged out.")
                    break
                elif choice == 10:
                    sys.exit()
                else:
                    print("Invalid option. Please choose between 1 and 10.")
            except ValueError:
                print("Invalid input. Please enter a number between 1 and 10.")
            except Exception as e:
                print(f"An error occurred: {e}")

    def customer_review(self):
        """
                Prompts the user to rate the shopping center and leave a review.

                Collects a rating from 1 to 5 and a text review, then saves them to the 'reviews.txt' file.

                Returns:
                    None
                """
        while True:
            try:
                self.rating = int(input("Rate Our Shopping Center on a scale from 1 to 5 (or 0 to go back): "))
                if self.rating == 0:
                    return  # Go back to the menu
                if 1 <= self.rating <= 5:
                    break
                else:
                    print("Rating should be between 1 and 5.")
            except ValueError:
                print("Please enter a valid integer.")

        self.new_rating = "*" * self.rating
        self.review = input("Please leave your review: ")
        try:
            with open("reviews.txt", "a+") as review_file:
                review_file.write(f"{self.c_name}-{self.new_rating}-{self.review}\n")
                print("Thank you for your review!")
        except Exception as e:
            print(f"An error occurred while saving your review: {e}")

    @staticmethod
    def load_reviews():
        """
               Loads and displays customer reviews from the 'reviews.txt' file.

               Reads the reviews file and displays the reviews in a tabulated format.

               Returns:
                   None
               """
        reviews_data = []
        try:
            with open("reviews.txt", "r") as file:
                reviews = file.readlines()
                if reviews:
                    for review in reviews:
                        name, rating, review_text = review.strip().split('-', 2)  # Split into three parts
                        reviews_data.append([name, rating, review_text])
                    print("\n--- Customer Reviews ---")
                    print(tabulate(reviews_data, headers=["User Names", "Ratings", "Reviews"], tablefmt="pretty"))
                else:
                    print("No reviews available.")
        except FileNotFoundError:
            print("No reviews found.")
        except Exception as e:
            print(f"An error occurred while loading reviews: {e}")

    def __eq__(self, other):
        """
                Compares two `Customer` instances for equality.

                Args:
                    other (object): The object to compare against.

                Returns:
                    bool: True if the instances are of the same class and have the same name and accounts, False otherwise.
                """
        if isinstance(other, Customer):
            return self.c_name == other.c_name and self.accounts == other.accounts
        return False

    def __str__(self):
        """
                Returns a string representation of the `Customer` instance.

                Returns:
                    str: A string containing the customer's name and account details.
                """
        accounts_str = "\n".join([f"Username: {user}, Name: {name}" for user, name in self.accounts.items()])
        return f"Customer Name: {self.c_name}\nAccounts:\n{accounts_str}"

class Admin(User):
    """
       A class representing an admin in the shopping system.

       Inherits from the `User` class and provides functionality specific to admin actions such as managing products,
       viewing users, and handling reviews.

       Methods:
           login():
               Handles the admin login process by verifying the name and password against stored credentials.

           menu():
               Displays the admin menu and handles interactions based on admin choices.

           add_product():
               Prompts the admin to enter details for a new product and adds it to the product list.

           remove_product():
               Prompts the admin to enter the name of a product to be removed from the product list.

           update_product():
               Prompts the admin to enter the name of a product to update its details.

           view_products():
               Displays all available products.

           view_users():
               Displays a list of all user accounts with their names and passwords.

           see_reviews():
               Displays customer reviews from the 'reviews.txt' file.

           see_user_history():
               Prompts the admin to enter a username and displays the order history for that user.

           __str__(self):
               Returns a string representation of the `Admin` instance.

           __eq__(self, other):
               Compares two `Admin` instances for equality based on the admin's name and password.
       """
    def __init__(self):
        """
                Initializes a new `Admin` instance.

                Calls the superclass constructor to load the user accounts.

                Args:
                    None
                """
        super().__init__()

    def login(self):
        """
                Handles the admin login process by verifying the name and password against stored credentials.

                Reads the admin credentials from the 'admin.txt' file and prompts the admin for their name and password.

                Returns:
                    None: Exits the login loop or returns to the main menu.
                """
        self.a_login = {}
        try:
            with open("admin.txt", "r") as f:
                admin_data = f.readlines()
                for j in admin_data:
                    data = j.split()
                    self.a_login[data[1]] = str(data[0])
        except FileNotFoundError:
            print("Admin accounts file not found.")
        except Exception as e:
            print(f"An error occurred while loading admin accounts: {e}")

        self.a_name = input("Enter Name: ")
        while True:
            self.a_password = input("Enter Password or press 1 to return to the main menu: ")
            if self.a_password == "1":
                return  # Return to the main menu

            if self.a_password in self.a_login and self.a_login[self.a_password] == self.a_name:
                print(f"\nWelcome Admin {self.a_name}! You have logged in successfully.")
                print("=" * 60)
                self.menu()
                break
            else:
                print("Invalid name or password for Admin. Please try again.")

    def menu(self):
        """
               Displays the admin menu and handles interactions based on admin choices.

               Provides options for adding, removing, and updating products, viewing products, managing users, and handling reviews.

               Returns:
                   None
               """
        print("************** Welcome To Admin Panel **************")
        while True:
            print(
                "\nAdmin Menu:\n"
                "1. Add Product\n"
                "2. Remove Product\n"
                "3. Update Product\n"
                "4. View All Products\n"
                "5. View All Users\n"
                "6. See Reviews\n"
                "7. See User History\n"
                "8. Logout\n"
                "9. Exit"
            )
            self.a_choice = input("Enter the number of choice (or 9 to exit): ")
            if self.a_choice == "1":
                self.add_product()
            elif self.a_choice == "2":
                self.remove_product()
            elif self.a_choice == "3":
                self.update_product()
            elif self.a_choice == "4":
                self.view_products()
            elif self.a_choice == "5":
                self.view_users()
            elif self.a_choice == "6":
                self.see_reviews()
            elif self.a_choice == "7":
                self.see_user_history()
            elif self.a_choice == "8":
                print("Logged out.")
                break
            elif self.a_choice == "9":
                sys.exit()
            else:
                print("Invalid choice! Please choose between 1 and 9.")

    def add_product(self):
        """
        Prompts the admin to enter details for a new product and adds it to the product list.

        Continuously prompts the admin for product details until valid data is entered or the admin chooses to go back.

        Raises:
            ValueError: If the input for price or quantity is not a valid numeric value.
            Exception: If an error occurs while adding the product.
        """
        while True:
            try:
                name = input("Enter Name Of Product (or press 0 to go back): ")
                if name == "0":
                    return  # Go back to the admin menu
                price = float(input("Enter Price Of Product: "))
                quantity = int(input("Enter Quantity of Product: "))

                product = Product()
                product.add_product(name, price, quantity)

                # print("Product added successfully.")
                break
            except ValueError:
                print("Invalid price or quantity. Please enter numeric values.")
            except Exception as e:
                print(f"An error occurred while adding the product: {e}")

    def remove_product(self):
        """
                Prompts the admin to enter the name of a product to be removed from the product list.

                Continuously prompts the admin for the product name until a valid name is entered or the admin chooses to go back.

                Raises:
                    Exception: If an error occurs while removing the product."""
        while True:
            try:
                name = input("Enter Name of Product To Remove (or press 0 to go back): ")
                if name == "0":
                    return  # Go back to the admin menu
                Product().remove_product(name)
                # print("Product removed successfully.")
                break
            except Exception as e:
                print(f"An error occurred while removing the product: {e}")

    def update_product(self):
        """
                Prompts the admin to enter the name of a product to update its details.

                Continuously prompts the admin for the product name until a valid name is entered or the admin chooses to go back.

                Raises:
                    Exception: If an error occurs while updating the product.
                """
        while True:
            try:
                name = input("Enter the Name of Product You Want to Update (or press 0 to go back): ")
                if name == "0":
                    return  # Go back to the admin menu
                Product().update_product(name)
                print("Product updated successfully.")
                break
            except Exception as e:
                print(f"An error occurred while updating the product: {e}")

    def view_products(self):
        """
               Displays all available products.

               Fetches and prints the list of products.

               Raises:
                   Exception: If an error occurs while viewing products.
               """
        try:
            Product().view_products()
        except Exception as e:
            print(f"An error occurred while viewing products: {e}")

    def view_users(self):
        """
        Displays a list of all user accounts with their usernames.

        Fetches user account details and prints them in a tabulated format.

        Raises:
            Exception: If an error occurs while loading user accounts.
        """
        try:
            self.accounts_details = self.load_accounts()
            usernames = [[username] for username in self.accounts_details.values()]
            print("\n--- User Accounts ---")
            print(tabulate(usernames, headers=["Username"], tablefmt="pretty"))
        except Exception as e:
            print(f"An error occurred while loading user accounts: {e}")

    def see_reviews(self):
        """
               Displays customer reviews from the 'reviews.txt' file.

               Fetches and prints the list of customer reviews.

               Raises:
                   Exception: If an error occurs while loading reviews.
               """
        try:
            Customer.load_reviews()
        except Exception as e:
            print(f"An error occurred while loading reviews: {e}")

    def see_user_history(self):
        """
                Prompts the admin to enter a username and displays the order history for that user.

                Continuously prompts the admin for a username until a valid one is entered or the admin chooses to go back.

                Raises:
                    Exception: If an error occurs while viewing user history.
                """
        while True:
            try:
                user_id = input("Enter Username to see his/her History (or press 0 to go back): ")
                if user_id == "0":
                    return  # Go back to the admin menu
                Order(user_id).history()
            except Exception as e:
                print(f"An error occurred while viewing user history: {e}")

    def __str__(self):
        """
               Returns a string representation of the `Admin` instance.

               Returns:
                   str: A string containing the admin's name and password.
               """
        return f"Admin(Name: {self.a_name}, Password: {self.a_password})"

    def __eq__(self, other):
        """
                Compares two `Admin` instances for equality.

                Args:
                    other (object): The object to compare against.

                Returns:
                    bool: True if the instances are of the same class and have the same name and password, False otherwise."""
        if isinstance(other, Admin):
            return self.a_name == other.a_name and self.a_password == other.a_password
        return False

class Product:
    """
       A class representing products in the shopping system.

       Manages product details including adding, removing, updating, and viewing products.

       Attributes:
           products (list): A class-level list containing all products.

       Methods:
           write_products_to_file():
               Writes the current list of products to the 'products.txt' file.

           add_product(name, price, quantity):
               Adds a new product to the product list and updates the 'products.txt' file.

           remove_product(name):
               Removes a product from the product list based on its name and updates the 'products.txt' file.

           renumber_products():
               Renumbers the products in the list after a product is removed.

           update_product(name):
               Updates the price or quantity of an existing product based on the provided name.

           load_products(filename="products.txt"):
               Loads products from the specified file into the class-level products list.

           view_products():
               Displays the list of all products in a tabulated format.

       """
    products = []

    def write_products_to_file(self):
        """
               Writes the current list of products to the 'products.txt' file.

               Creates or overwrites the 'products.txt' file with the product details, including serial number, name, price, and quantity.

               Raises:
                   Exception: If an error occurs while writing products to the file.
               """
        try:
            with open("products.txt", "w") as product_list:
                product_list.write(f"{'S.No':20}{'Name':20}{'Price':20}{'Quantity':20}\n")
                for details in Product.products:
                    product_list.write(f"{details[0]:20}{details[1]:20}{details[2]:20}{details[3]:20}\n")
        except Exception as e:
            print(f"An error occurred while writing products to the file: {e}")

    def add_product(self, name, price, quantity):
        """
                Adds a new product to the product list and updates the 'products.txt' file.

                Checks if the product already exists by name and either adds a new product or notifies that the product exists.

                Args:
                    name (str): The name of the product.
                    price (float): The price of the product.
                    quantity (int): The quantity of the product.

                Raises:
                    ValueError: If the price or quantity is not a valid number.
                    Exception: If an error occurs while adding the product.
                """
        self.load_products()
        for product in Product.products:
            if name == product[1]:  # Assuming name is the second element
                print("Product already exists")
                return

        if Product.products:
            s_no = int(Product.products[-1][0]) + 1
        else:
            s_no = 1

        new_product = [f"{s_no}", name, price, quantity]
        Product.products.append(new_product)
        try:
            self.write_products_to_file()
            print("Product added successfully")
        except Exception as e:
            print(f"An error occurred while adding the product: {e}")

    def remove_product(self, name):
        """
                Removes a product from the product list based on its name and updates the 'products.txt' file.

                Searches for the product by name and, if found, removes it from the list, renumbers remaining products, and writes changes to the file.

                Args:
                    name (str): The name of the product to remove.

                Raises:
                    Exception: If an error occurs while removing the product.
                """
        self.load_products()
        for product in Product.products:
            if name == product[1]:  # Assuming name is the second element
                Product.products.remove(product)
                self.renumber_products()
                try:
                    self.write_products_to_file()
                    print(f"Product '{name}' removed successfully")
                except Exception as e:
                    print(f"An error occurred while removing the product: {e}")
                return
        print("This Product does not exist!!")

    def renumber_products(self):
        """
               Renumbers the products in the list after a product is removed.

               Updates the serial numbers of the products to ensure they are sequential.

               Raises:
                   None
               """
        for index, product in enumerate(Product.products):
            product[0] = str(index + 1)

    def update_product(self, name):
        """
                Updates the price or quantity of an existing product based on the provided name.

                Prompts the user to choose whether to update the price or quantity, then applies the update.

                Args:
                    name (str): The name of the product to update.

                Raises:
                    ValueError: If the new price or quantity is not a valid number.
                    Exception: If an error occurs while updating the product.
                """
        self.load_products()
        print("What do you want to update:\n1. Price\n2. Quantity")
        update_choice = input("Enter the number of the choice you want to update: ")

        if update_choice == "1":
            new_price = input("Enter the updated price: ")
            for product in Product.products:
                if name == product[1]:
                    product[2] = new_price
                    try:
                        self.write_products_to_file()
                        print(f"Price of '{name}' updated successfully")
                    except Exception as e:
                        print(f"An error occurred while updating the price: {e}")
                    return
            print(f"Product '{name}' not found")

        elif update_choice == "2":
            new_quantity = input("Enter the updated quantity: ")
            for product in Product.products:
                if name == product[1]:
                    product[3] = new_quantity
                    try:
                        self.write_products_to_file()
                        print(f"Quantity of '{name}' updated successfully")
                    except Exception as e:
                        print(f"An error occurred while updating the quantity: {e}")
                    return
            print(f"Product '{name}' not found")

        else:
            print("Invalid choice")

    def load_products(self, filename="products.txt"):
        """
               Loads products from the specified file into the class-level products list.

               Reads the product details from the file and updates the class-level product list.

               Args:
                   filename (str): The name of the file to load products from (default is 'products.txt').

               Returns:
                   list: The list of products loaded from the file.

               Raises:
                   FileNotFoundError: If the file does not exist.
                   Exception: If an error occurs while loading products.
               """
        Product.products.clear()  # Clear the current list to avoid duplicate entries
        try:
            with open(filename, "r") as f:
                data = f.readlines()
                for line in data[1:]:  # Skip the header line
                    line = line.rstrip("\n")
                    prod_data = line.split()
                    Product.products.append(prod_data)
        except FileNotFoundError:
            print("No products file found. Starting with an empty product list.")
        except Exception as e:
            print(f"An error occurred while loading products: {e}")
        return Product.products

    def view_products(self):
        """
               Displays the list of all products in a tabulated format.

               Fetches the product details and prints them in a table.

               Raises:
                   Exception: If an error occurs while viewing products.
               """
        self.load_products()  # Ensure products are loaded before viewing
        products_data = [[details[0], details[1], details[2], details[3]] for details in Product.products]
        print(tabulate(products_data, headers=["S.No", "Name", "Price", "Quantity"], tablefmt="pretty"))


class ShoppingCart:
    """
        A class representing a user's shopping cart.

        Manages the addition, removal, and viewing of products in the cart, as well as saving and loading the cart's state.

        Attributes:
            user_id (str): The ID of the user who owns the cart.
            cart_file (str): The filename for saving the cart's state.
            cart (list): A list of items in the cart, where each item is represented as a list [product_id, product_name, quantity, price].

        Methods:
            load_cart():
                Loads the cart's state from the file.

            save_cart():
                Saves the cart's state to the file.

            __add__(product_quantity_tuple):
                Adds a product to the cart with the specified quantity.

            __sub__(product_id):
                Removes a product from the cart based on its ID.

            add_to_cart(product_id, quantity):
                Adds a product to the cart with the specified quantity.

            delete_from_cart(product_id):
                Removes a product from the cart based on its ID.

            view_cart():
                Displays the contents of the cart.

            clear_cart():
                Clears all items from the cart and restores the quantities of removed products.

            restore_quantities(items=None):
                Restores the quantities of products in the inventory based on the cart or specified items.

        """
    def __init__(self, id):
        """
                Initializes a ShoppingCart instance for a specific user.

                Args:
                    id (str): The ID of the user for whom the cart is created.
                """
        self.user_id = id
        self.cart_file = f"cart_{id}.txt"
        self.cart = self.load_cart()

    def load_cart(self):
        """
               Loads the cart's state from the file.

               Returns:
                   list: A list of items in the cart, where each item is a list [product_id, product_name, quantity, price].

               Raises:
                   Exception: If an error occurs while loading the cart from the file.
               """
        try:
            with open(self.cart_file, "r") as f:
                return [line.strip().split(",") for line in f.readlines()]
        except FileNotFoundError:
            # File not found, return an empty list
            return []
        except Exception as e:
            print(f"An error occurred while loading the cart: {e}")
            return []

    def save_cart(self):
        """
               Saves the cart's state to the file.

               Raises:
                   Exception: If an error occurs while saving the cart to the file.
               """
        try:
            with open(self.cart_file, "w") as f:
                for item in self.cart:
                    f.write(",".join(item) + "\n")
        except Exception as e:
            print(f"An error occurred while saving the cart: {e}")

    def __add__(self, product_quantity_tuple):
        """
                Adds a product to the cart with the specified quantity.

                Args:
                    product_quantity_tuple (tuple): A tuple containing the product ID and the quantity to be added.

                Returns:
                    ShoppingCart: The updated ShoppingCart instance.

                Raises:
                    ValueError: If the quantity is not a valid number.
                    Exception: If an error occurs while adding the product to the cart or updating the inventory.
                """
        product_id, quantity = product_quantity_tuple
        try:
            products = Product().load_products()  # Use Product() instance to access product methods
            product = next((p for p in products if p[0] == str(product_id)), None)
            if product:
                available_quantity = int(product[3])  # Index 3 contains the quantity in stock
                if available_quantity >= quantity:
                    product[3] = str(available_quantity - quantity)  # Update the quantity in stock
                    self.cart.append([product[0], product[1], str(quantity), product[2]])  # Add product to cart
                    self.save_cart()  # Save cart to file

                    # Update the Product.products list with the modified product quantity
                    Product.products[int(product[0]) - 1][3] = product[3]

                    # Write the updated product list to file
                    Product().write_products_to_file()

                    print(f"Added {product[1]} to cart.")
                else:
                    print(f"Not in stock. Available quantity for {product[1]} is {available_quantity}.")
            else:
                print("Product not found.")
        except ValueError:
            print("Please enter a valid quantity.")
        except Exception as e:
            print(f"An error occurred while adding the product to the cart: {e}")
        return self

    def __sub__(self, product_id):
        """
                Overloaded method to remove a product from the shopping cart.

                Args:
                    product_id (str): The ID of the product to remove from the cart.

                Returns:
                    ShoppingCart: Returns the ShoppingCart instance for method chaining.
                """
        try:
            # Find the item in the cart
            item_to_remove = next((item for item in self.cart if item[0] == str(product_id)), None)

            if item_to_remove:
                # Restore the quantity for the specific item
                self.restore_quantities([item_to_remove])  # Restore quantities for the specific item

                # Remove the item from the cart
                self.cart.remove(item_to_remove)
                self.save_cart()  # Save the cart to file

                print(f"Deleted {item_to_remove[1]} from cart.")
            else:
                print("Product not found in cart.")
        except Exception as e:
            print(f"An error occurred while deleting the product from the cart: {e}")
        return self

    def add_to_cart(self, product_id, quantity):
        """
                Public method to add a product to the shopping cart.

                Args:
                    product_id (str): The ID of the product to add.
                    quantity (int): The quantity of the product to add.
                """
        self + (product_id, quantity)

    def delete_from_cart(self, product_id):
        """
                Public method to delete a product from the shopping cart.

                Args:
                    product_id (str): The ID of the product to delete from the cart.
                """
        self - product_id

    def view_cart(self):
        """
               Displays the contents of the shopping cart.11
               """
        try:
            if not self.cart:
                print("\nYour cart is currently empty.\n")
            else:
                headers = ["S.No", "Product", "Quantity"]
                data = [[item[0], item[1], item[2]] for item in self.cart]
                print("\nYour Cart:")
                print(tabulate(data, headers, tablefmt="fancy_grid"))
                print("\nTotal items in your cart: {}.".format(len(self.cart)))
        except Exception as e:
            print(f"An error occurred while viewing the cart: {e}")

    def clear_cart(self):
        """
                Clears all items from the shopping cart after user confirmation.
                """
        try:
            confirmation = input("Are you sure you want to clear your cart? (y/n): ")
            if confirmation.lower() == 'y':
                self.restore_quantities()  # Restore the quantities for all items in the cart
                self.cart = []
                self.save_cart()  # Save the empty cart to file
                print("Cart cleared.")
            else:
                print("Cart not cleared.")
        except Exception as e:
            print(f"An error occurred while clearing the cart: {e}")

    def restore_quantities(self, items=None):
        """
               Restores product quantities after removing items from the shopping cart.

               Args:
                   items (list, optional): List of items to restore quantities for. Defaults to None.
                       If None, restores quantities for all items in the cart.
               """
        try:
            products = Product().load_products()  # Load the current product list
            product_dict = {product[0]: product for product in products}  # Map product_id to product data

            if items is None:
                items = self.cart  # Restore quantities for all items in the cart
            else:
                # Extract product IDs from the provided items list
                item_ids = {item[0] for item in items}
                items = [item for item in self.cart if item[0] in item_ids]

            for item in items:
                product_id, _, quantity, _ = item
                if product_id in product_dict:
                    product = product_dict[product_id]
                    product[3] = str(int(product[3]) + int(quantity))  # Restore the quantity in stock

            # Write the updated product list to file
            Product().write_products_to_file()
        except Exception as e:
            print(f"An error occurred while restoring product quantities: {e}")

# Assuming Product class and its methods load_products() and write_products_to_file() are defined elsewhere

class Order:
    """
    A class to handle user orders, including calculating the bill, performing checkout,
    updating order history, and viewing order history.

    Attributes:
        user_name (str): The username of the user who placed the order.

    Methods:
        __init__(self, user_name):
            Initializes an instance of the Order class.

        calculate_bill(self, cart):
            Calculates the total bill for the items in the cart.

        checkout(self, user_cart):
            Processes the checkout, calculates the total bill, and updates order history.

        update_history(self, cart, total_bill):
            Appends the order details to the user's order history file.

        format_order_history(self, cart, total_bill):
            Formats the order details into a string suitable for writing to the history file.

        history(self):
            Reads and prints the user's order history from the history file.
    """

    def __init__(self, user_name):
        """
        Initializes an instance of the Order class.

        Args:
            user_name (str): The username of the user who placed the order.
        """
        self.user_name = user_name

    def calculate_bill(self, cart):
        """
        Calculates the total bill for the items in the cart.

        Args:
            cart (list): The list of items in the cart.

        Returns:
            float: The total bill for the items in the cart.
        """
        total_bill = 0.0
        try:
            for item in cart:
                quantity = int(item[2].strip())
                price_per_unit = float(item[3].strip())
                total_bill += price_per_unit * quantity
        except ValueError as e:
            print(f"Error converting price or quantity: {e}")
        except Exception as e:
            print(f"An unexpected error occurred while calculating the bill: {e}")

        return total_bill

    def checkout(self, user_cart):
        """
        Processes the checkout, calculates the total bill, and updates order history.

        Args:
            user_cart (list): The list of items in the cart.

        Returns:
            bool: True if checkout was successful, False otherwise.
        """
        total_bill = self.calculate_bill(user_cart)
        print(f"Total Bill: ${total_bill:.2f}")
        confirmation = input("Confirm checkout (yes/no): ").strip().lower()
        if confirmation == "yes":
            if self.update_history(user_cart, total_bill):
                print(f"{self.format_order_history(user_cart,total_bill)}")# Check if history update was successful
                print("Checkout successful. Thank you for shopping!")
                cart_file = f"cart_{self.user_name}.txt"
                # Clear the cart after successful checkout
                try:
                    with open(cart_file, "w") as f:
                        f.write("")  # Clear the cart file
                except Exception as e:
                    print(f"An error occurred while clearing the cart: {e}")
            else:
                print("Checkout failed during history update.")
            return True  # Signal success
        else:
            print("Checkout cancelled.")
            return False  # Signal failure or cancellation

    def update_history(self, cart, total_bill):
        """
        Appends the order details to the user's order history file.

        Args:
            cart (list): The list of items in the cart.
            total_bill (float): The total bill for the order.

        Returns:
            bool: True if the order history was updated successfully, False otherwise.
        """
        try:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open(f"{self.user_name}_history.txt", "a") as history_file:
                history_file.write(f"Checkout Date and Time: {current_time}\n")
                history_file.write("".join(['*' for _ in range(50)]) + "\n")
                history_file.write(self.format_order_history(cart, total_bill))
                history_file.write("".join(['*' for _ in range(50)]) + "\n\n")
            return True  # Signal that the history was updated successfully
        except Exception as e:
            print(f"An error occurred while updating the order history: {e}")
            return False  # Signal that the history update failed

    def format_order_history(self, cart, total_bill):
        """
        Formats the order details into a string suitable for writing to the history file.

        Args:
            cart (list): The list of items in the cart.
            total_bill (float): The total bill for the order.

        Returns:
            str: A formatted string representing the order history.
        """
        formatted_history = f"{'Product':<20} {'Quantity':<10} {'Price':<10}\n"
        formatted_history += "".join(['-' for _ in range(50)]) + "\n"
        for item in cart:
            formatted_history += f"{item[1]:<20} {item[2]:<10} ${item[3]:<10}\n"
        formatted_history += "".join(['=' for _ in range(50)]) + "\n"
        formatted_history += f"Total Bill: ${total_bill:.2f}\n"
        return formatted_history

    def history(self):
        """
        Reads and prints the user's order history from the history file.
        """
        try:
            with open(f"{self.user_name}_history.txt", "r") as history_file:
                content = history_file.read()
                if not content.strip():  # Check if content is empty or only whitespace
                    print("You do not have any order history")
                else:
                    print(f"Order History for {self.user_name}:")
                    print(content)
        except FileNotFoundError:
            print("No order history found.")
        except Exception as e:
            print(f"An error occurred while reading order history: {e}")

# client code
print("***************** Welcome to Shopping Center *****************")
print("\nExplore our wide range of products and enjoy a seamless shopping experience!")

while True:
    print("\nMain Menu:")
    print("1. 'Create Account'")
    print("2. 'Login'")
    print("3. 'Quit'")

    try:
        choice = int(input("\nEnter The Choice Number (1-3): "))
        if choice == 1:
            print("\n--- Create Account ---")
            a = input("Enter your Name: ")
            Customer(a).create_account()
        elif choice == 2:
            print("\n--- Login ---")
            print("1. Admin")
            print("2. Customer")
            print("3. Return to Main Menu")

            while True:
                try:
                    login_choice = int(input("\nEnter Your Login Choice (1-3): "))
                    if login_choice == 1:
                        Admin().login()
                        break
                    elif login_choice == 2:
                        a = input("Enter your Name: ")
                        Customer(a).login()
                        break
                    elif login_choice == 3:
                        break  # Return to the Main Menu
                    else:
                        print("Invalid Choice! Please enter 1, 2, or 3.")
                except ValueError:
                    print("Invalid input! Please enter a number.")

        elif choice == 3:
            print("Thank you for visiting the Shopping Center. Have a great day!")
            sys.exit()
        else:
            print("Invalid Choice! Please enter 1, 2, or 3.")
    except ValueError:
        print("Invalid input! Please enter a number.")
    except Exception as e:
        print(f"An error occurred: {e}")






