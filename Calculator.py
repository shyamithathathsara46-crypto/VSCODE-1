name = input("What Is Your Name :")
print(f"Hello {name}")
import math

#Combined Calculator and Area Calculator Program

program=input("what is the programe you want to use (Calculator or Area Calculator) :")
if program == "Area Calculator":

#Area Calculator Program
    Shape = input(f"Welcome To The Area Calculator {name}, What Would You Like To Calculate The Area Of ?")

    if Shape == "Rectangle":
          Length = float(input("Please Enter The Length Of The Rectangle:"))
          Width = float(input("Please Enter The Width Of The Rectangle:")) 
          Area = Width*Length
          Area = round(Area, 2)
          print(f"The Area Is : {Area}cm²")
          print(f"Thank You For Using The Area Calculator {name}")     
    elif Shape == "Circle":
          radius = float(input("Please Enter The Radius Of The Circle:"))
          Area_Circle = math.pi * radius ** 2
          Area_Circle = round(Area_Circle, 2)
          print(f"The Area Of The Circle Is : {Area_Circle}cm²")
          print(f"Thank You For Using The Area Calculator {name}")     
    elif Shape == "Triangle":
          base = float(input("Please Enter The Base Of The Triangle:"))
          height = float(input("Please Enter The Height Of The Triangle:"))
          Area_Triangle = 0.5 * base * height
          Area_Triangle = round(Area_Triangle, 2)
          Hypotenuse = math.sqrt(pow(base, 2) + pow(height, 2))
          print(f"The Area Of The Triangle Is : {Area_Triangle}cm²")
          print(f"The Hypotenuse Of The Triangle Is : {Hypotenuse}cm")
          print(f"Thank You For Using The Area Calculator {name}")           
    else: 
          print("Invalid Shape Selected. Please Choose Rectangle, Circle, or Triangle.")
   

#Calculator Program

elif program == "Calculator":
    num1 = float(input("Enter the first number: "))
    operator = input("Enter an operator (+, -, *, /): ")
    num2 = float(input("Enter the second number: "))

    if operator == "+":
        result = num1 + num2
        print(f"The result of {num1} + {num2} is: {result}")
    elif operator == "-":
        result = num1 - num2
        print(f"The result of {num1} - {num2} is: {result}")
    elif operator == "*":
        result = num1 * num2
        print(f"The result of {num1} * {num2} is: {result}")
    elif operator == "/":
        if num2 != 0:
            result = num1 / num2
            print(f"The result of {num1} / {num2} is: {result}")
        else:
            print("Error: Division by zero is not allowed.")
    else:
        print("Invalid operator. Please use +, -, *, or /.")
else:
    print("Invalid program selected. Please choose 'Calculator' or 'Area Calculator'.")
    print ("Thank You For Using The Calculator Program")


