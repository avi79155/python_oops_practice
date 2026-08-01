class Bank:
   Bank_name="deuron bank"

   def __init__(self,account_no,holder_name,balance=0):
      self.account_no = account_no
      self.holder_name = holder_name
      self.__balance = balance

   def deposit(self,amount):
      if amount > 0:
         self.__balance +=amount
         print(f"{amount} deposited successfully")

      else:
         print("invalide amount")

   def withdraw(self,amount):
      if amount < self.__balance:
         self.__balance -=amount
         print(f"{amount}deposited successfully")

      else:
         print("invalide amount")

   def display(self):
      print("-----account  dealtiles",Bank.Bank_name)
      print("name",self.holder_name)
      print("account_no",self.account_no)
      print("balance",self.__balance)

   def cheackbalance(self):
      print("balance",self.__balance)

   @classmethod
   def changename(cls,new_name):
      cls.bank_name = new_name

   @staticmethod
   def banckrule():
      print("deuron bank")

   
account = Bank(123,"aviansh",3000)

while True:
    print("----bank mangement  system -----") 
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Account Details")
    print("5. Bank Rules")
    print("6. Change Bank Name")
    print("7. Print Object")
    print("8. Exit")

    choice = input("enter the input")

    if choice =="1":
       money = int(input("ente the deaposte ammpunt"))
       account.deposit(money)

    elif choice=="2":
       money = int(input("enter withdraw amount"))
       account.withdraw(money)

    elif choice =="3":
      account.cheackbalance()


    elif choice =="4":
       account.display()

    elif choice =="5":
       name =input("entrer the new name")
       Bank.changename(name)
       print("name changed")

account = BankAccount(1001, "Avinash", 5000)

while True:
    print("\n====== BANK MANAGEMENT SYSTEM ======")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Account Details")
    print("5. Bank Rules")
    print("6. Change Bank Name")
    print("7. Print Object")
    print("8. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        amount = float(input("Enter Deposit Amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter Withdraw Amount: "))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        account.display()

    elif choice == "5":
        BankAccount.bank_rules()

    elif choice == "6":
        name = input("Enter New Bank Name: ")
        BankAccount.change_bank_name(name)
        print("Bank Name Updated Successfully!")

    elif choice == "7":
        print(account)

    elif choice == "8":
        print("Thank You for Using Bank Management System!")
        break

    else:
        print("Invalid Choice!")