import random


def roll_dice_randrange():
    return random.randrange(1,7) # 1 to 6


random. seed (42) #seeding

print ("first roll:",roll_dice_randrange())

print("second roll:",roll_dice_randrange())
