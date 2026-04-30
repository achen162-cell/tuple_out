# import os

print("Tuple Out: INST_126 Final Project\nAndrew Chen")

players_entered = False
#while not players_entered:
while not players_entered:    
    number_of_players = input("Enter number of players: ")
    if number_of_players in ["1", "2", "3", "4", "5"]:
        print("valid")
        number_of_players = int(number_of_players)
        print(number_of_players)
        players_entered = True
    else:
        print("Invalid, please enter an integer 1-5.")

# print(f"{type(number_of_players)}")

player_turn = 1

# roll_number = 1
# dice_values = (0, 0, 0)

# print(f"\n--- Roll #{roll_number} ---")
# for dice, value in enumerate(dice_values, 1):
#     print(f"Dice {dice}: {value}")
# print(f"Results: {dice_values}")