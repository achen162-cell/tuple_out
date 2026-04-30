# import os
import numpy as np
import game_functions

print("Tuple Out: INST_126 Final Project\nAndrew Chen")

players_entered = False
#while not players_entered:
while not players_entered:    
    number_of_players = input("Enter number of players: ")
    if number_of_players in ["1", "2", "3", "4", "5"]:
        number_of_players = int(number_of_players)
        players_entered = True
    else:
        print("Invalid, please enter an integer 1-5.")

# print(f"{type(number_of_players)}")
if number_of_players != 1:
    player_turn = 1
    roll_number = 1
    turn_results = []
    flag_two = False
    flag_three = False
    dice_one_results = np.random.randint(1, 7)
    turn_results.append(dice_one_results)
    dice_two_results = np.random.randint(1, 7)
    if dice_two_results in turn_results:
        flag_two
    turn_results.append(dice_two_results)
    dice_three_results = np.random.randint(1, 7)
    if dice_two_results in turn_results:
        flag_three
    turn_results.append(dice_three_results)
    print(turn_results)
    results = (dice_one_results, dice_two_results, dice_three_results)
    print(f"\n--- Player {player_turn}, Roll #{roll_number} ---")
    for dice, value in enumerate(results, 1):
        print(f"Dice {dice}: {value}")
    print(f"Results: {results}")
    # print(f"{type(results)}")
    if flag_two:
        reroll_two = game_functions.get_mode("Reroll Dice 2? (Y/N): ")
        if reroll_two:
            print("Rerolling Dice 2...")
    if flag_three:
        reroll_three = game_functions.get_mode("Reroll Dice 3? (Y/N): ")
        if reroll_two:
            print("Rerolling Dice 3...")