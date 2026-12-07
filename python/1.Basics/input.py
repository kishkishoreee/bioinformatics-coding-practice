#input fuction is used to get input from the user
name=input("what is your name? ")
print(name)
#input always consider the user input as a string
a=input("enter the a value? ")
print(type(a))
b=int(a)-10 
print(b)
a=int(a)  #here im changing the data type from str to int 
print(type(a))

#example: ask the user weight in pounds and convert it into kilogram 
w_lbs=input("what is your weight in pounds? ")
w_lbs=float(w_lbs)
w_kg=w_lbs*0.45
print(w_kg)