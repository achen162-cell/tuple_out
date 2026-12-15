import game_functions

# printing title
print("\n" + "=" * 100)
print("-" * 32, "Tuple Out: INST_126 Final Project", "-" * 32, "\nby Andrew Chen")
print("=" * 100)

print("How to Play")
print(" - Each player rolls three dice per turn\n - Dice that land on the same number as another are 'frozen' and cannot be rerolled")
print(" - All unfrozen dice can be rerolled)\n - Points per round is determined by sum of all three dice")
print(" - Rolling three of the same number: 0 points; TUPLE OUT\n - Pass turn to keep current points")
print(" - (Multiplayer/Singleplayer vs CPU) First to the target score wins!\n - (Singleplayer vs High Score) Try to beat the High Score in 10 turns")
print("=" * 100)

# asks number of players for game
number_of_players = game_functions.gameconfig(prompt="Enter number of players (1-4): ", lower_bound=1, upper_bound=4, error_msg="Please enter a valid integer 1-4")
print("=" * 100)
gamemode = None
# Multiplayer mode
if number_of_players != 1:
    # Players enter length of game
    target = game_functions.gameconfig(prompt="Please enter target score (50-200): ", lower_bound=50, upper_bound=200, error_msg="ValueError: Please enter a valid integer 50-200")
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
    gamemode_chosen = False
    while not gamemode_chosen:
        try:
            gamemode = int(input("[1] Play against CPU    [2] Play for High Score\n").strip())
            if gamemode == 1 or gamemode == 2:
                gamemode_chosen = True
            else:
                raise ValueError
        except ValueError:
            print("Enter either [1] or [2]")
    
    if gamemode == 1:
        # Players enter length of game
        target = game_functions.gameconfig(prompt="Please enter target score (50-200): ", lower_bound=50, upper_bound=200, error_msg="ValueError: Please enter a valid integer 50-200")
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
    else:
        with open("highscore.txt") as read_highscore:
            highscore = int(read_highscore.read())
        print("=" * 100)
        print(f"High Score: {highscore}")
        scores = {1:0}
        endgame = False
        turn = 0
        while not endgame:
            while turn < 10:
                turn += 1
                game_functions.print_scoreboard(scores)
                round_score = game_functions.play_turn(1)

                scores[1] += round_score
                
                print(f"You score {round_score} points. Total: {scores[1]}")
            endgame = True

    
print("*" * 43, "FINAL SCORES", "*" * 43)
for player, score in scores.items():
    print(f"* Player {player}: {score}")
if gamemode == 2:
    if scores[1] > highscore:    
        print("* NEW HIGH SCORE *")
        with open("highscore.txt", mode = "w") as write_highscore:
            write_highscore.write(str(scores[1]))
    else:
        print(f"High Score: {highscore}")
#     print(f"{high_score}")
print("=" * 100)
print(" " * 43, "Game Over", " " * 43, "\n", " " * 37, "Thank you for playing!")
print("=" * 100, "\n")