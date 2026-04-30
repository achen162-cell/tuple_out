# import os
import numpy as np

# printing title
print("\n" + "=" * 100)
print("-" * 32, "Tuple Out: INST_126 Final Project", "-" * 32, "\nby Andrew Chen")
print("=" * 100)

# asks number of players for game
players_entered = False
while not players_entered:    
    try:
        number_of_players = int(input("Enter number of players (1-4): "))
        if 1 <= number_of_players <= 4:
            break
        else:
            print("Please enter an integer 1-4.")
    except ValueError:
        print("Please enter a valid number.")
print("=" * 100)

target = 100
print("\nRules")
print(" - Each player rolls 3 dice per turn.\n - Dice that land on the same number as another cannot be re-rolled. ")
print(" - Rolling 3 of the same number results in 0 points (TUPLE OUT)\n - Reroll or pass to keep points")
print(f" - First to {target} points wins!")

# Multiplayer mode
if number_of_players != 1:
    # Scoreboard dictionary
    scores = {player: 0 for player in range(1, number_of_players + 1)}
    endgame = False
    # Main game
    while not endgame:
        # Each player turn
        for player_turn in range (1, number_of_players + 1):
            # pass_turn = false until player elects to pass or tuples out
            pass_turn = False
            # round score resets to zero for each player's new turn
            round_score = 0

            # printing scoreboard at the beginning of each player's turn
            print("=" * 100)
            print("SCOREBOARD:")
            for player in range(1, number_of_players + 1):
                print(f"Player {player}: {scores[player]}")
            print("=" * 100)
            print(f"PLAYER {player_turn}")
            print(f"\nPlayer {player_turn} Rolls:")
            
            # rolling dice for current player, result is an array
            player_roll = np.array(np.random.choice([1, 2, 3, 4, 5, 6], size = 3))

            # loop until player elects to pass turn or player tuples out
            while not pass_turn:
                # enumerate() goes through each number of player_roll and assigns it to a die, starting with Dice 1
                # prints each die with the number and value that it landed on
                for dice, value in enumerate(player_roll, start = 1):
                    print(f" Dice {dice}: {value}")

                # checks if player has tupled out. set() gets rid of all repeats, if all 3 numbers are
                # the same, length of set(player_roll()) would equal 1
                if len(set(player_roll)) == 1:
                    print("-" * 50)
                    print("TUPLE OUT")
                    print("-" * 50)
                    # resets score for round to 0 if tuple out
                    round_score = 0
                    # forces player to forfeit turn
                    pass_turn = True
                    break
                else:
                    # as long as player doesn't tuple out, score for the round is the sum of all numbers rolled
                    # if player rerolls, the new numbers will overwrite the previous ones, except frozen
                    round_score = int(np.sum(player_roll))
                # self explanatory, prints current score (only kept when player elects to pass)
                print(f"Current score: {round_score}")

                # 2 lists: frozen dice and free dice
                # frozen dice lists which dice [0, 1, 2] have values appear more than once
                frozen_dice = [dice for dice, val in enumerate(player_roll) if np.sum(player_roll == val) > 1]
                # free dice indicates any dice not in list frozen dice
                free_dice = [dice for dice in [0, 1, 2] if dice not in frozen_dice]
                
                # players can elect to pass turn even if none of their dice values match
                while True:
                    turn_nav = input("(P)ass turn or (R)eroll?: ").lower().strip()
                    # pass means turn ends, pass_turn = True
                    if turn_nav == "p":
                        pass_turn = True
                        break
                    # if player elects to reroll, program rerolls a subset of player_roll; whichever dice are free
                    elif turn_nav == "r":
                        # changes only the free dice (all three or just one, depending on previous roll of turn)
                        player_roll[free_dice] = np.random.choice([1, 2, 3, 4, 5, 6], size = len(free_dice))
                        break
                    # avoids error by only allowing user to input the letters 'p' or 'r'
                    else:
                        print("Please enter either 'P' or 'R'.")
                    print()
            # adds value to given player's overall score when player decides to keep score/tuples out
            # uses the player indicator player_turn to know which item to add to
            # adds current round_score to previous
            scores[player_turn] += round_score
            # prints output in terminal detailing which player earned how many points, and their current total
            print(f"Player {player_turn} scores {round_score} points. Total: {scores[player_turn]}")
            # checks if the player has reached or exceeded the target
            if scores[player_turn] >= target:
                print("=" * 100)
                print(f"\nPlayer {player_turn} wins! Score: {scores[player_turn]}")
                print("=" * 100)
                # notifies players and ends game if a player has reached the target
                endgame = True
                break
# Singleplayer mode
else:
    # for singleplayer, scores are only for the player and the computer. 1 and "Computer" used as keys
    # initial score set to zero
    scores = {1:0, "Computer":0}
    endgame = False
    # player goes first
    player_turn = True
    while not endgame:
        # script is different if it is computer's turn
        # script is the same as multiplayer for human player in singleplayer mode, other than scoreboard
        while player_turn:
            pass_turn = False
            round_score = 0

            print("=" * 100)
            print("SCOREBOARD:")
            print(f"Player 1: {scores[1]}")
            print(f"COMPUTER: {scores["Computer"]}")
            print("=" * 100)
            print(f"PLAYER {1}")
            print(f"\nPlayer {1} Rolls:")
            player_roll = np.array(np.random.choice([1, 2, 3, 4, 5, 6], size = 3))

            while not pass_turn:
                for dice, value in enumerate(player_roll, start = 1):
                    print(f" Dice {dice}: {value}")

                if len(set(player_roll)) == 1:
                    print("-" * 50)
                    print("TUPLE OUT")
                    print("-" * 50)
                    round_score = 0
                    pass_turn = True
                    player_turn = False
                    break
                else:
                    round_score = int(np.sum(player_roll))
    
                print(f"Current score: {round_score}")

                frozen_dice = [dice for dice, val in enumerate(player_roll) if np.sum(player_roll == val) > 1]
                free_dice = [dice for dice in [0, 1, 2] if dice not in frozen_dice]
                
                while True:
                    turn_nav = input("(P)ass turn or (R)eroll?: ").lower().strip()
                    if turn_nav == "p":
                        pass_turn = True
                        player_turn = False
                        break
                    elif turn_nav == "r":
                        player_roll[free_dice] = np.random.choice([1, 2, 3, 4, 5, 6], size = len(free_dice))
                        break
                    else:
                        print("Please enter either 'P' or 'R'.")
                    print()
            scores[1] += round_score
            print(f"Player {1} scores {round_score} points. Total: {scores[1]}")
            if scores[1] >= target:
                print("=" * 100)
                print(f"\nPlayer {player_turn} wins! Score: {scores[1]}")
                print("=" * 100)
                end_game = True
                break
        # Computer turn
        while not player_turn:
            pass_turn = False
            round_score = 0

            print("=" * 100)
            print("SCOREBOARD:")
            print(f"Player 1: {scores[1]}")
            print(f"COMPUTER: {scores["Computer"]}")
            print("=" * 100)
            print("COMPUTER")
            print("\nCOMPUTER Rolls:")
            player_roll = np.array(np.random.choice([1, 2, 3, 4, 5, 6], size = 3))

            # Computer decision guide on whether to pass or reroll
            while not pass_turn:
                for dice, value in enumerate(player_roll, start = 1):
                    print(f" Dice {dice}: {value}")

                if len(set(player_roll)) == 1:
                    print("-" * 50)
                    print("TUPLE OUT")
                    print("-" * 50)
                    round_score = 0
                    pass_turn = True
                    player_turn = True
                    break
                else:
                    round_score = int(np.sum(player_roll))
    
                print(f"Current score: {round_score}")

                frozen_dice = [dice for dice, val in enumerate(player_roll) if np.sum(player_roll == val) > 1]
                free_dice = [dice for dice in [0, 1, 2] if dice not in frozen_dice]
                print(frozen_dice)
                print(free_dice)

                while True:
                    if len(free_dice) == 1 and round_score >= 5:
                        print("Passing, only 1 free dice, score above/= 10.")
                        pass_turn = True
                        player_turn = True
                        break
                    elif len(free_dice) == 1:
                        print("Rolling, 1 free dice, under 4.")
                        player_roll[free_dice] = np.random.choice([1, 2, 3, 4, 5, 6], size = len(free_dice))
                        break
                    elif len(free_dice) == 3 and round_score > 11:
                        print("Passing, 3 free dice, score above/= 11")
                        pass_turn = True
                        player_turn = True
                        break
                    elif len(free_dice) == 3 and round_score <= 11:
                        print("Rolling, 3 free dice, score under/= 10.")
                        player_roll[free_dice] = np.random.choice([1, 2, 3, 4, 5, 6], size = len(free_dice))
                        break
                    else:
                        print("Passing")
                        pass_turn = True
                        player_turn = True
                        break
                    print()
            scores["Computer"] += round_score
            print(f"COMPUTER scores {round_score} points. Total: {scores["Computer"]}")
            if scores["Computer"] >= target:
                print("=" * 100)
                print(f"\nCOMPUTER wins! Score: {scores["Computer"]}")
                print("=" * 100)
                endgame = True
                break

print("Game Over")
print("=" * 100, "\n")
