# A farmer has 17 cows, all but 6 die. How many are left?
# Answer is 6.

cow=17
death=0
while cow>6:
    cow -=1
    death +=1
    print("The remaining cows are",cow)
    print("The total death is",death)

#You enter a dark room with a single match. In the room there is a candle, a kerosene lamp, and a fireplace. Which do you light first?

print("You enter a dark room with one match stick.")
print("In the room, there is a candle, a kerosene lamp, and a fireplace.")

# First step: light the match
print("First, you light the MATCH stick!")

# Now ask choice
choice = input("What do you want to light next? (candle / lamp / fireplace): ")

if choice.lower() == "candle":
    print("You light the candle.")
elif choice.lower() == "lamp":
    print("You light the kerosene lamp.")
elif choice.lower() == "fireplace":
    print("You light the fireplace.")
else:
    print("Invalid choice.")

#Write a program to ask the user for three numbers and print the largest.
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
if(a>b and a>c):
    print(a)
elif(b>c):
    print(b)
else:
    print(c)

#or
a=int(input("enter a number:"))
b=int(input("enter a number:"))
c=int(input("enter a number:"))
print("The biggest number is",max(a,b,c))

'''Number Guessing (Easy)
Computer has a secret number between 1 and 10
Ask user to guess until they are correct
Print "Too high" or "Too low" until the correct answer'''
import random
system=random.randint(1,10)
for attempt in range(1,6):
    user=int(input("enter a num :"))
    if(system==user):
        print("Correct! 🎉 You guessed it in", attempt, "tries")
        break
    elif(system<user):
        print("Too low")
    else:
        print("Too High")

'''Ask user for a number n
Print how many numbers between 1 and n are even and how many are odd'''
user=int(input("enter a number :"))
odd_count=0
even_count=0
for i in range(1,user+1):
    if(i%2==0):
        print(i)
        even_count=even_count+1
    else:
        print(i)
        odd_count=odd_count+1

print("total number of even count",even_count)
print("total number of odd count",odd_count)

'''Simple Calculator (Loop Based)
Ask user to enter two numbers
Ask which operation (+, -, *, /) they want
Perform it
Ask if they want to calculate again → repeat until user says No'''
while True: 
    a=int(input("enter a number:"))
    b=int(input("enter a number:"))
    symbol=input("Ask the user which opeartion is need enter in symbol :")
    if(symbol=="+"):
        print(a+b)
    elif(symbol=="-"):
        print(a-b)
    elif(symbol=="*"):
        print(a*b)
    elif(symbol=="/"):
        print(a/b)
        if b != 0:
            print("Result =", a / b)
        else:
            print("0/0 is not allowed brooo")
    else:
        print("INVALID BROOO")
    
    calculate_again=input("enter a value True OR False :").lower()
    if(calculate_again!="True"):
        print("okk byee broo")
        break