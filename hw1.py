class Bankaccount:
    #constructor
    def __init__(self,balence,secret):
        self.__balance=balence
        self.__secret= secret
       

    #method
    def check_balance(self,secret):
        if secret==self.__secret:
            print("Your remaining balance is:" , self.__balance)
        else:
            print("Invalid secret number")
         
    #withdraw
    def withdraw(self,secret,withdraw):
        if secret==self.__secret:
                    pull=self.__balance-withdraw
                    if pull<0:
                        print("You don't have enough money")
                    else:
                        self.__balance=pull
                        print("withdraw Successfully")
                        print("Your remain balance after withdraw is ",self.__balance)
        else:
            print("Invalide secert number")
    #deposit
    def deposit(self,secret,deposit):
         if secret==self.__secret:
              push=self.__balance+deposit
              if deposit<0:
                   print("Can not deposit")
              else:
                   self.__balance=push
                   print("Deposit Successfully")
                   print("Your remain balance after deposit is ",self.__balance)
         else:
              print("Invalide secert number")


                   




    #Transfer    
    def transfer(self,secret,ammount,Receiver):
         if secret== self.__secret:
            self.__balance-=ammount
            if ammount<=0:
                    print("Can Not Transfer")
            if ammount>self.__balance:
                    print("You don't have enough momey")
            else:
                Receiver.__balance+=ammount
                print("Your Transfer is successfully")
                print("Your remaining balance:", self.__balance)

         else:
              print("Invalide secert number")  

    #pay for service
    def pay_service(self,secret,ammount, service_name):
         if secret== self.__secret:
            self.__balance-=ammount
            if ammount<=0:
                 print("Can not pay") 
            if ammount>self.__balance:
                 print("You Don't have enuogh money")
            else:
                 print("Service Name:",service_name)
                 print("Your Payment Successfully")
                 print("Your remaining balance:",self.__balance)
         else:
              print("Invilide secret number")
                 
     
                
                           

    #run account
    def run_account(self,name,account,receiver):
         print("Name:", name)
         in_secret=input("Input your screct number:")
         account.check_balance(secret=in_secret)

         in_ammount1=input("Input your ammount to withdraw:")
         in_secret=input("Input your screct number:")
         account.withdraw(secret=in_secret,withdraw=float(in_ammount1))

         in_ammount2=input("Input your ammount to deposit:")
         in_secret=input("Input your screct number:")
         account.deposit(secret=in_secret,deposit=float(in_ammount2))

         in_ammount3=input("Input your ammount to Transfer:")
         in_secret=input("Input your screct number:")
         account.transfer(secret=in_secret,ammount=float(in_ammount3),Receiver=receiver)

         in_ammount4=input("Input your ammount to pay for service:")
         in_secret=input("Input you secret number:")
         in_servicename=input("Input your service name:")
         account.pay_service(secret=in_secret,ammount=float(in_ammount4),service_name=in_servicename)



         




# savdy=Bankaccount(20000,"123")
# savdy.run_account(name="Savdy",account=savdy,receiver=None)
savdy=Bankaccount(100,"1234")

pisey=Bankaccount(10000,"123")
pisey.run_account(name="pisey",account=pisey,receiver=savdy)

#check savdy account
# print("Savdy Account:")
# savdy.check_balance("1234")









        