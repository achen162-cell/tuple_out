import numpy as np

def roll_dice(sides_per_dice = range(1, 7), number_of_dice = 3):
    """
    Rolls a given number of dice, default 6 sided dice, default = 3 dice
    """
            
    return np.random.choice(sides_per_dice, size = number_of_dice)

def get_frozen_and_free(player_roll):
    """
    Checks which dice have repeated values and which are available to reroll
    """
    frozen = [dice for dice, val in enumerate(player_roll)
                if np.sum(player_roll == val) > 1]
    free = [dice for dice in range(len(player_roll))
                if dice not in frozen]
    return frozen, free

def tuple_out(player_roll):
    """
    Checks if player roll has 3 of the same values
    """
    return len(set(player_roll)) == 1

# test all 3 of the above together
# roll_dice() # should return 3 random dice values between 1 and 6 in an array
# get_frozen_and_free(player_roll) # freezes any dice that match with another, returns a list of dice positions that are frozen vs free
# player_roll = np.array([1, 1, 1]) # sets player_roll to an imaginary tuple out
# tuple_out(player_roll) # activates if all values of player_roll are the same and should return true after previous line

def play_turn(player_name, is_computer = False):
    """
    Plays one turn given who the player is and whether game is in multiplayer or singleplayer mode
    """
    player_roll = roll_dice()
    round_score = 0
    pass_turn = False

    while True:
        for dice, val in enumerate(player_roll, start=1):
            print(f" Dice {dice}: {val}")
    
    if tuple_out(player_roll):
        print("-" * 50)
        print("TUPLE OUT")
        print("-" * 50)
        round_score = 0
        pass_turn = True
        return round_score, pass_turn

    round_score = int(np.sum(player_roll))
    print(f"Current score: {round_score}")

    frozen, free = get_frozen_and_free(player_roll)

    if not is_computer:
        decision = input("(P)ass turn or (R)eroll?: ").lower().strip()
    else:
        decision = # need computer decision as a function
    
    if decision == "p":
        pass_turn = True
        return round_score, pass_turn
    elif decision == "r":
        pass_turn = False
        player_roll[free] = roll_dice(number_of_dice = len(free))
    else:
        print("Please enter either 'P' or 'R'.")

