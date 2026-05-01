import game_functions

# printing title
print("\n" + "=" * 100)
print("-" * 32, "Tuple Out: INST_126 Final Project", "-" * 32, "\nby Andrew Chen")
print("=" * 100)

print("Rules")
print(" - Each player rolls 3 dice per turn.\n - Dice that land on the same number as another cannot be re-rolled. ")
print(" - Rolling 3 of the same number results in 0 points (TUPLE OUT)\n - Reroll or pass to keep points")
print(" - First to the goal number of points wins!")
print("=" * 100)

# asks number of players for game
players_entered = False
while not players_entered:    
    try:
        number_of_players = int(input("Enter number of players (1-4): ").strip())
        if 1 <= number_of_players <= 4:
            break
        else:
            print("Please enter an integer 1-4.")
    except ValueError:
        print("Please enter a valid number.")
print("=" * 100)

# Players enter length of game
target_entered = False
while not target_entered:
    try:    
        target = int(input("Please enter what you would like to play to (number 50-200): ").strip())
        if 50 <= target <= 200:
            break
        else:
            raise ValueError
    except ValueError:
        print("ValueError: Value must be an intege4r between 50 and 200!")
        

# Multiplayer mode
if number_of_players != 1:
    # Scoreboard dictionary
    scores = {player: 0 for player in range(1, number_of_players + 1)}
    endgame = False
    # Main game
    while not endgame:
        # Each player turn
        for player_turn in range(1, number_of_players + 1):
            game_functions.print_scoreboard(scores)
            round_score = game_functions.play_turn(player_turn)        
            
            scores[player_turn] += round_score
            # prints output in terminal detailing which player earned how many points, and their current total
            print(f"Player {player_turn} scores {round_score} points. Total: {scores[player_turn]}")
            # checks if the player has reached or exceeded the target
            if scores[player_turn] >= target:
                endgame = game_functions.print_winner(player_turn, scores[player_turn])
                break
# Singleplayer mode
else:
    # for singleplayer, scores are only for the player and the computer. 1 and "CPU" used as keys
    # initial score set to zero
    scores = {1:0, "CPU":0}
    endgame = False
    # player goes first
    while not endgame:
        # loops through between player and CPU
        for player_turn, player_key in [(1, 1), (2, "CPU")]:
            game_functions.print_scoreboard(scores)
            # runs turns with singleplayer set to True
            round_score = game_functions.play_turn(player_turn, in_singleplayer = True)
            
            scores[player_key] += round_score
            # prints output in terminal
            print(f"Player {player_key} scores {round_score} points. Total: {scores[player_key]}")
            # checks if either player or CPU has won
            if scores[player_key] >= target:
                endgame = game_functions.print_winner(player_key, scores[player_key])
                break
    
print("*" * 43, "FINAL SCORES", "*" * 43)
for player, score in scores.items():
    print(f"* Player {player}: {score}")
print("=" * 100)
print(" " * 43, "Game Over", " " * 43, "\n", " " * 37, "Thank you for playing!")
print("=" * 100, "\n")
