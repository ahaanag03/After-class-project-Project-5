import random
from colorama import init, Fore, Style
init(autoreset=True)

game = {"rock", "scissors", "paper"}


def player_move():
    move = ""
    while move not in game:
        move = input("Enter your move (rock, scissors, or paper) Make sure word is lowercase: ")

        if move not in game:
            print("Invalid move. Please try again.")

    return move


def ai_move():
    possible_moves = [i for i in game]
    move = random.choice(possible_moves)

    return move


def check_win(player, ai):
    win_conditions = [
        ("rock", "scissors"),
        ("scissors", "paper"),
        ("paper", "rock")
    ]

    if (player, ai) in win_conditions:
        return True
    else:
        return False


def rock_paper_scissors():
    print("Welcome to a game of rock, paper, and scissors!")
    player_name = input(Fore.GREEN + "Enter your name: " + Style.RESET_ALL)

    while True:

        player_symbol = player_move()
        ai_symbol = ai_move()
        print("AI chose:", ai_symbol)

        if player_symbol == ai_symbol:
            print("It's a tie!")

        elif check_win(player_symbol, ai_symbol):
            print("Congratulations! " + player_name + ", you have won the game!")

        else:
            print("AI has won the game!")

        play_again = input("Do you want to play again? (yes/no): ").lower()

        if play_again != 'yes':
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    rock_paper_scissors()