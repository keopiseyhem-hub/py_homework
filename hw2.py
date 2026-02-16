class BankAccount:
    def __init__(self,balance,secret,name):
        self._balance=balance
        self._secret=secret
        self.name=name
    def chack_balance(self,secret):
        if secret==self._secret:
            print("Your rimaining balance is:",self._balance)
        else:
            print("Invalid secert number")
    def withdraw(self,secret,amount):
        if secret==self._secret:
            remain=self._balance-amount
            if remain<0:
                print("Don't have enough money")
            else:
                self._balance=remain
                print("Withdrawal successfully.Your remaining balance is",self._balance)
        else:
            print("Invalid secret number")
    def deposit(self,amount,secret):
        if secret==self._secret:
            if amount<0:
                print("Invalid amount")
            else:
                self._balance+=amount
                print("Deposit success.Your remaining balance is:",self._balance)
        else:
            print("Invalid Secret number")
            
    def recievice(self,amount,from_account):
        if from_account:
            self._balance+=amount
        else:
            print("failed")

    def transfer(self,amount,transfer_to,secret):
        if secret==self._secret:
            remain=self._balance-amount
            if remain<0:
                print("Don't have enough money")
            else:
                transfer_to.recievice(amount,self)
                self._balance=remain
                print("Transfer successfully")
                print("Your remaining balance is:",self._balance)
        else:
            print("Invalid secret number")




class SavingAccount(BankAccount):
    def caclulate_interest(self):
        print("Print caclulate interest")
        self._balance+=10
        print("Your balance now is:",self._balance)


class StudentBankAccount(BankAccount):
    def withdraw(self, secret, amount):
        if amount>500:
            print("Student Cannot withdeaw money more then 500.")
        else:
            return super().withdraw(secret, amount)
    
class Premiumsaving(SavingAccount):
    def deposit(self, amount, secret):
        bonus=amount*0.02
        total_amount=amount+bonus
        print("Your bonus:",bonus)
        print("Your total amount:",total_amount)
        return super().deposit(amount, secret)
    

class BusinessAccount(BankAccount):
    def take_loan(self,amount,secret):
        if secret== self._secret:
            if amount>0:
                self._balance+=amount
                print("Loan approved",amount)
                print("Your new balance",self._balance)
            else:
                print("Invalide loan amount")
        else:
            print("Invalalide Secret Number")



pisey=BankAccount(1000,"123","pisey")
savdy=BankAccount(1000,"1234","savdy")


# Sopeavy=SavingAccount(balance=1000,secret="12345",name="Sopeavy")
# Sopeavy.caclulate_interest()
# Sopeavy.chack_balance(secret="12345")
Sopeavy=StudentBankAccount(balance=10000,secret="12345",name="Sopeavy")
Sopeavy.withdraw(secret="12345",amount=2000)
Sopeavy=Premiumsaving(balance=1000,secret="12345",name="Sopeavy")
Sopeavy.deposit(amount=10,secret="12345")
Sopeavy=BusinessAccount(balance=1000,secret="12345",name="Sopeavy")
Sopeavy.take_loan(amount=1000,secret="12345")








