import math
import random

# Check all possible winning combinations
WIN_COMBINATIONS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]


# Check the result of the game
def utility(state):
    for a, b, c in WIN_COMBINATIONS:
        if state[a] == state[b] == state[c] != " ":
            return 1 if state[a] == "X" else -1

    if " " not in state:
        return 0

    return None


# Check whether the game has ended
def terminal_test(state):
    return utility(state) is not None


# Return available positions
def actions(state):
    return [i for i in range(9) if state[i] == " "]


# Generate the next state
def result(state, action, player):
    new_state = state.copy()
    new_state[action] = player
    return new_state


# MAX-VALUE: Find the best result for X (computer)
def max_value(state):
    if terminal_test(state):
        return utility(state)

    v = -math.inf

    for action in actions(state):
        v = max(v, min_value(result(state, action, "X")))

    return v


# MIN-VALUE: Find the best result for O (human)
def min_value(state):
    if terminal_test(state):
        return utility(state)

    v = math.inf

    for action in actions(state):
        v = min(v, max_value(result(state, action, "O")))

    return v


# Choose the best move using Minimax
def minimax_decision(state):
    best_value = -math.inf
    best_actions = []

    for action in actions(state):
        value = min_value(result(state, action, "X"))

        if value > best_value:
            best_value = value
            best_actions = [action]
        elif value == best_value:
            best_actions.append(action)

    return random.choice(best_actions)


# Display the board
def display_board(state):
    print()
    for i in range(0, 9, 3):
        print(" " + " | ".join(state[i:i + 3]))
        if i < 6:
            print("---+---+---")
    print()


# Main game
def play():
    state = [" "] * 9

    human = "O"
    computer = "X"

    # Randomly select who plays first
    human_first = random.choice([True, False])

    print("===== TIC-TAC-TOE =====")
    print("You are O")
    print("Computer is X")
    print("Positions:")
    print(" 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9")

    if human_first:
        print("\nYou play first!")
        current_player = human
    else:
        print("\nComputer plays first!")
        current_player = computer

    while True:
        display_board(state)

        # Computer's turn
        if current_player == computer:
            print("Computer is thinking...")
            move = minimax_decision(state)
            state[move] = computer
            print("Computer chose position", move + 1)

        # Human's turn
        else:
            try:
                move = int(input("Enter position (1-9): ")) - 1

                if move not in actions(state):
                    print("Invalid position! Try again.")
                    continue

                state[move] = human

            except ValueError:
                print("Please enter a number from 1 to 9.")
                continue

        # Check whether the game has ended
        if terminal_test(state):
            break

        # Switch players
        current_player = (
            human if current_player == computer else computer
        )

    display_board(state)

    score = utility(state)

    if score == 1:
        print("Computer wins!")
    elif score == -1:
        print("Congratulations! You win!")
    else:
        print("The game is a draw!")


# Start the game
if __name__ == "__main__":
    play()