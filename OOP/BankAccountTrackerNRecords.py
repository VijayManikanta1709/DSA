class Bank:
    id=0
    def __init__(self,name1):
        Bank.id+=1
        self.name=name1
        self.acc_no=Bank.id
        self.balance=0
    def deposit(self,amount):
        self.balance=amount+self.balance
        print("Sucess")
    def withdrawl(self,a):
        if a>self.balance:
            print("Insufficient Balance")
        else:
            self.balance=self.balance-a
            return True
    def checkBalance(self):
        print("Balance Amount : ",self.balance)
    def display(self):
        print("Name",self.name)
        print("Acc No",self.acc_no)
        print("Balance",self.balance)
d={}
while True:
    print("1.Create Account")
    print("2.Deposit")
    print("3.WithDrawl")
    print("4.Display Details")
    print("5.Check Balance")
    print("6.Transfer amount")
    print("7.Exit")
    ch=int(input())
    match ch:
        case 1:
            print("Enter name: ")
            s=input()
            b=Bank(s)
            d[Bank.id]=b
            print("Account Details",s,b.id)
        case 2:
            i=int(input("Enter id"))
            a=int(input("Enter amount"))
            d[i].deposit(a)
        case 3:
            i=int(input("Enter id"))
            a=int(input("Enter amount"))
            d[i].withdrawl(a)
        case 4:
            i=int(input("Enter id"))
            d[i].display()
        case 5:
            i=int(input(("Enter Id:")))
            d[i].checkBalance()
        case 6:
            acc1=int(input("Enter acc1 id"))
            acc2=int(input("Enter acc2 id"))
            am=int(input(("Enter Amount to Transfer")))
            if d[acc1].withdrawl(am):
                d[acc2].deposit(am)
        case 7:
            exit()
        case _:
            print("Invalid Choice...")

    