import numpy as np

def roll_dice():
    """
    Rolls three six-sided dice.
    """
    return tuple(np.random.randint(1, 7, size = 3))
# test
# roll_dice() # should give a random tuple of 3 integers from 1-6

def display_dice(dice_values, roll_number = 1):
    """
    Displays the current dice values in readable format.
    """
    
# test
# display_dice((2, 3, 4), 1) # should return ---Roll #1--- followed by Dice 1, 2, and 3 and their values of 2, 3, and 4

def get_reroll(dice_one, dice_two, dice_three):
    """
    Asks user which dice to reroll.
    """
    # to_reroll = input("Enter ")