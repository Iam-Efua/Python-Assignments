#randomly guess a number Francisca
import random
print("you have 3 chances")
user = int(input("enter a number between 1,80:"))
guess=random.randint(1,80)
for i in range(3):
  if user==guess:
    print("you guessed right")
    break
  elif user>guess:
    print("your guess is higher")
    user=int(input("try again enter another number"))
    continue
  elif user<guess:
    print("your guess is lower")
    user=int(input("try again enter another number"))
    continue
  else:
    print("our number is not realistic")
else:
    print("you runned out of chances)")
