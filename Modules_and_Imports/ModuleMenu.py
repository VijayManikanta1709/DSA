import NumberOperations
import Calci
class LessThanEqualToZeroException:
    pass
while True:
    print("------------------------------")
    print("1.Calculate Operations")
    print("2.Number Operations")
    print("3.Exit")
    print("------------------------------")
    ch=int(input("Enter your choice : "))
    match ch:
        case 1:
            x=int(input("Enter First value : "))
            y=int(input("Enter Second Value : "))
            print("------------------------------")
            print("Addition : ",Calci.add(x,y))
            print("Subtraction :",Calci.subtract(x,y))
            print("Multiplication :",Calci.multiply(x,y))
            try:
                print(" Floor Divide : ",Calci.divide(x,y))
                print("Int Divide : ",Calci.intdivide(x,y))
                print("Mod Division : ",Calci.moddivision(x,y))
            except ZeroDivisionError:
                print("Can't Divide By Zero")
        case 2:
            x=int(input("Enter a number : "))
            try:
                if x==0:
                    raise LessThanEqualToZeroException
                else :
                    print("------------------------------")
                    print("Double a number ",NumberOperations.double(x))
                    print("Half a number : ",NumberOperations.half(x))
                    print("Cube a number : ",NumberOperations.cube(x))
                    print("Square a number : ",NumberOperations.square(x))
            except :
                print("All Values Are Zero")
        case 3:
            exit()
            
