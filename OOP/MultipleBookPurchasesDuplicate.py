
class Book:
    books=0
    def __init__(self,title1,author1,publisher1,price1):
        self.__title=title1
        self.__author=author1
        self.__publisher=publisher1
        self.__price=price1
        Book.books+=1
    def purchase(self,n):
        self.__ncp=n
        self.total=n*self.__price
        if self.total>=1 and self.total<100:
            self.discount=0
        elif self.total>=100 and self.total<200:
            self.discount=self.total*0.1
        elif self.total>=200 and self.total<300:
            self.discount=self.total*0.2
        elif self.total>=300 and self.total<400:
            self.discount=self.total*0.4
        else:
            self.discount=self.total*0.5
        self.total=self.total-self.discount
    def display(self):
        print(self.__title,self.__author,self.__publisher,self.discount,self.total)
n=int(input("Enter no.of Books: "))
for i in range(n):
    a=input()
    b=input()
    c=input()
    d=int(input())
    b1=Book(a,b,c,d)
    n=int(input("Enter no.of copies: "))
    b1.purchase(n)
    b1.display()
        
        