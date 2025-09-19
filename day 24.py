print("Infinity Dice Game")
print()
import random
def roll_dice():

  print()
  sides = int(input("How many sides would you like on your dice? "))

  roll = random.randint(1, sides)
  
  print()
  print(f"Your dice has {sides} sides and you rolled a {roll}")
  
  print()
  rollAgain = input("Would you like to roll again? (yes/no): ")
  if rollAgain == "yes":
    roll_dice()
  else:
    print()
    print("Thank you for playing!")
    exit()

roll_dice()

