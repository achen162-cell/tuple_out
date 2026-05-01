import numpy as np

def gameconfig(prompt, lower_bound, upper_bound, error_msg):
    """
    Allows user to configurate different numerical settings
    """
    while True:
        try:
            setting = int(input(f"{prompt}").strip())
            if lower_bound <= setting <= upper_bound:
                return setting
            else:
                raise ValueError
        except ValueError:
            print(f"{error_msg}")
# test
# gameconfig(prompt="test", lower_bound=1, upper_bound=2, error_msg="error")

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
def print_scoreboard(scores):
    """
    Prints scores
    """
    print("=" * 100)
    print("SCOREBOARD")
    for player, score in scores.items():
        print(f"Player {player}: {score}")
    print("=" * 100)
# test
# print_scoreboard(scores={1:2, 2:3})

def computer_decision(score, free_dice):
    """
    Computer decision making function, returns p or r
    """
    if len(free_dice) == 1 and score >= 5:
        print("Passing.")
        return "p"
    elif len(free_dice) == 1:
        print("Rerolling.")
        return "r"
    elif len(free_dice) == 3 and score > 11:
        print("Passing.")
        return "p"
    elif len(free_dice) == 3 and score <= 11:
        print("Rerolling.")
        return "r"
    else:
        return "r"
# test
# computer_decision(6, [0]) # pass
# computer_decision(3, [0]) # reroll
# computer_decision(13, [0, 1, 2]) # pass
# computer_decision(10, [0, 1, 2]) # reroll

def play_turn(player_name, in_singleplayer = False):
    """
    Plays one turn given who the player is and whether game is in multiplayer or singleplayer mode
    """
    player_roll = roll_dice()
    round_score = 0
    pass_turn = False

    while not pass_turn:
        print("-" * 100)
        if not in_singleplayer:
            print(f"\nPlayer {player_name} Rolls: ")
        elif in_singleplayer and player_name == 2:
            print("CPU Rolls: ")
        else: 
            print("Player 1 Rolls: ")
        for dice, val in enumerate(player_roll, start=1):
            print(f" Dice {dice}: {val}")
    
        if tuple_out(player_roll):
            print("%" * 100)
            print("TUPLE OUT")
            print("%" * 100)
            round_score = 0
            pass_turn = True
            return round_score

        round_score = int(np.sum(player_roll))
        print(f"Current score: {round_score}")

        frozen, free = get_frozen_and_free(player_roll)

        if not in_singleplayer:
            decision = input("(P)ass turn or (R)eroll?: ").lower().strip()
        elif in_singleplayer and player_name == 1:
            decision = input("(P)ass turn or (R)eroll?: ").lower().strip()
        elif player_name == 2:
            decision = computer_decision(round_score, free)
        
        if decision == "p":
            pass_turn = True
            return round_score
        elif decision == "r":
            pass_turn = False
            player_roll[free] = roll_dice(number_of_dice = len(free))
        else:
            print("Please enter either 'P' or 'R'.")
    
def print_winner(winner, score):
    """
    Prints who the winner is
    """
    print("=" * 100)
    print(f"Player {winner} wins! Score: {score}")
    print("=" * 100)
    endgame = True
    return endgame
# test
# print_winner(1, 100)