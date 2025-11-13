class Bank:

    def __init__(self, bank_name):
        self._bankName = bank_name
        self._customers = []

    def addCustomer(self, first, last):
        new_customer = Customer(first, last)
        self._customers.append(new_customer)

    def getNumOfCustomers(self):
        return len(self._customers)

    def getCustomer(self, index):
        return self._customers[index]

class Account:

    def __init__(self, init_balance):
        self._balance = init_balance

    def getBalance(self):
        return self._balance
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        else:
            return False
        
    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        else:
            return False
        
class Customer:

    def __init__(self, first, last):
        self._firstName = first
        self._lastName = last
        self._account = None

    def getFirstName(self):
        return self._firstName
    
    def getLastName(self):
        return self._lastName
    
    def getAccount(self):
        return self._account
    
    def setAccount(self, account):
        self._account = account

bank = Bank("MyBank")

bank.addCustomer("Alice", "Smith")

customer = bank.getCustomer(0)
customer.setAccount(Account(100))

customer.getAccount().deposit(50)
customer.getAccount().withdraw(30)

print(customer.getAccount().getBalance())


