weight = float(input("Enter weight"))
height = float(input("Enter height"))
bmi = weight/(height**2)
print(bmi)
match bmi:
    case x if x < 18.5 :
        print("Under Weight")
    case x if x > 18.5 and x<=24.9:
        print("Normal")
    case x if x > 25 and x<=28.9:
        print("Over weight")
    case x if x >=30 :
        print("Obesity")
    case _ :
        print("Invalid")