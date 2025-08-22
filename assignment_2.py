#Task 1 
Greetings = "Hello"
Greetings = Greetings.lower()
print(Greetings)

#Task 2
Time = "HeLLo WoRLd"
print(Time.swapcase())

#Task 3
Age = "HelloWorld"
letter_remove1= 'H'
letter_remove2 = 'W'
print(Age. replace(letter_remove1 ,'').replace(letter_remove2 , ''))

#Task 4
Raymond = "EngiNEEr"
upper = sum(c.isupper() for c in Raymond)
lower = sum(c.islower() for c in Raymond)
print(f"Uppercase: {upper} , Lowercase: {lower}")



#Task 5
data_type = "Data-Driven@2025!"
print(''.join(c for c in data_type if c.isalpha()))

#Task 6
a= int(input("first number: "))
b= int(input("second number : "))
c = int(input("third number: "))
Q= (a+b+c)/2
d= Q*(Q-a)*(Q-b)*(Q-c)
v= d**0.5
print("our Q and v is" ,Q,v) 

#Task 7
list_names = ["Audrey", "Vinnie", "Nattie", "Wonder","Jeremiah"]
list_scores = [85, 92, 76, 88, 95]
list_prizes = ["Silver", "Gold", "Bronze", "Silver", "Gold"]

print("Name".ljust(15), "|", "Score".center(15), "|", "Prize".rjust(10))
print("-" * 60)

for i in range(len(list_names)):  
     name = list_names[i]  
     score = str(list_scores[i]) 
     prize = list_prizes[i]  
     print(name.ljust(15), "|", score.center(15), "|", prize.rjust(10))


#Task 8
import string
Greetings= "Hello, World!"
Greetings = Greetings.strip()
Greetings = Greetings.translate(str.maketrans('', '', string.punctuation))
Greetings = Greetings.replace(" ", "")

print(Greetings)