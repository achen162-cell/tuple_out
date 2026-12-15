Tuple Out

How to Run:
- In Terminal, navigate to the directory containing this README.md file as well as the tuple_out.py file, the game_functions.py file, and the highscore.txt file
- numpy must be installed in environment
- use following command to run game:
python tuple_out.py

Rules:
- Each player rolls 3 6-sided dice per turn.
- Dice that land on the same number as another are 'frozen' and cannot be rerolled
- All unfrozen dice can be rerolled
- Points per round is determined by sum of all three dice
- Rolling 3 of the same number: 0 points; TUPLE OUT
- Pass turn to keep current points
- (Multiplayer/Singleplayer vs CPU) First to target score wins!
- (Singleplayer vs High Score) Try to get the highest score in 10 turns!

This game supports up to 4 players. If 1 player is selected, player elects to play for the high score (stored locally) or versus the CPU.

Game Flow:
    Player(s) enter number of players (1-4)
    Player(s) enter desired target score (50-200)
    If 1 player, player elects to play for the high score (stored locally) or versus the CPU

    Each turn:
        Script rolls 3 dice and displays values
        Player decides whether to reroll or pass
        Score is added onto player's score

    TUPLE OUT results in a score of 0 added, immediately begins next player's turn

    In singleplayer vs CPU mode, CPU makes decisions on whether to reroll based on its score for 
    the current round and number of frozen dice.

Credits:
Thank you to Professor Scott Jackson for his instruction and tutorials
