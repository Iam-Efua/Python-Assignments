#write a program using the users name telling the user
name=input("enter your name:")
chosen_number=int(input("Hi " + name +" ,please enter a number:" ))
if chosen_number % 2 == 0:
    print("Hi " + name + " your number" + str(chosen_number)+" , means its  an even number")
else:
    print("Hello "+ name + " your number " + str(chosen_number) + ", is an odd number")