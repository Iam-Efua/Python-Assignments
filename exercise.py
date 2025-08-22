#write a program using the users name telling the user
name=input("enter your name:")
chosen_number=int(input("Hi " + name +" ,please enter a number:" ))
if chosen_number % 2 == 0:
    print("Hi " + name + " your number" + str(chosen_number)+" , means its  an even number")
else:
    print("Hello "+ name + " your number " + str(chosen_number) + ", is an odd number")
        
#Prebuilt functions, input()

def greet():
    print("Hello")
    print("You are welcome")
    print("Have a nice day!")

greet()

def greet(name,age):
    print("Hello",name,"You are",age,"years old!")
greet("Natalia",20)
greet("Franca",22)
greet("Vicentia",24)