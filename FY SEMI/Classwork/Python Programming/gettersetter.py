
class BankAccount:

    def __init__(self, account_no, balance):
      # Initialize variables
      self.account_no=account_no
      self.__balance=balance

    # Getter method
    def get_balance(self):
      return self.__balance

    # Setter method
    def set_balance(self,balance):
      if self.__balance>=0:
        self.__balance=balance
        print("Balance updated successfully!")
      else:
        print("Amount is invalid")

    # Display method
    def display(self):
      print("Account Number:",self.account_no)
      print("Balance:",self.__balance)

# Create object
b1=BankAccount(101,5000)

# Display old balance
print("Old Balance:",b1.get_balance())

# Update balance
b1.set_balance(8000)

# Display new balance
print("New Balance:",b1.get_balance())