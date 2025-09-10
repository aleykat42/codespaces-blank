print("Hello World!")

gold = 0
print(f"You have {gold} gold!")
print ("You enter a room. You see a large dog protecting a chest. What do you do?")
print ("1) Fight it")
print ("2) Sneak around it")
print ("3) Flee")

choice = input ("Enter the number of your choice")
if choice == "1":
    print ("You fight the dog!")
    print ("You die.")
    exit ()
if choice == "2":
    print ("You sneak around the dog...")
    print ("You get the chest! +50000 gold")
if choice == "3":
    print ("You flee the room!")
else:
    print ("Invalid choice!")

def print_gold(gold):
    print(f"You have {gold} gold!")

print_gold(gold)
