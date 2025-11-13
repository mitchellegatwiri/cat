import random
print("welcome to skylink airplane")
name = input ("enter your name \n")
destination = input ("enter your destination \n")
flight_number = input ("enter the flight number \n")
seat = str(input("enter your seat class(economy/business/first class)\n"))
ticket_number = random.randint(1,100)
if seat =="economy":
    ticket = 8000
elif seat =="business":
    ticket = 15000
elif seat =="first class":
    ticket = 25000
else:
    print("invalid")
print(f" name : {name}")
print(f"destination : {flight_number}")
print(f"flight number : {flight_number}")
print(f"seat class P: {seat}")
print(f"ticket number : {ticket_number}")
