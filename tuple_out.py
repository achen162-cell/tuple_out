import game_functions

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
            game_functions.print_scoreboard(scores)
            round_score, pass_turn = game_functions.play_turn(player_turn)        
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
    scores = {1:0, "CPU":0}
    endgame = False
    # player goes first
    player_turn = True
    while not endgame:
        # script is different if it is computer's turn
        # script is the same as multiplayer for human player in singleplayer mode, other than scoreboard
        while player_turn:
            game_functions.print_scoreboard(scores)
            round_score, pass_turn, player_turn = game_functions.play_turn("1", multiplayer = False)
            scores[1] += round_score
            print(f"Player {1} scores {round_score} points. Total: {scores[1]}")
            if scores[1] >= target:
                print("=" * 100)
                print(f"Player {player_turn} wins! Score: {scores[1]}")
                print("=" * 100)
                endgame = True
                break
        # Computer turn
        while not player_turn:
            game_functions.print_scoreboard(scores)
            round_score, pass_turn, player_turn = game_functions.play_turn("CPU", multiplayer = False, is_computer = True)
            scores["CPU"] += round_score
            print(f"CPU scores {round_score} points. Total: {scores["CPU"]}")
            if scores["CPU"] >= target:
                print("=" * 100)
                print(f"\CPU wins! Score: {scores["CPU"]}")
                print("=" * 100)
                endgame = True
                break

print("Game Over\nThank you for playing!")
print("=" * 100, "\n")
