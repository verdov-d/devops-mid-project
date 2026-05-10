import random
import os

# perm variables
FORWARD = 1
BACKWARD = 2
MIN_REPEAT = 1
MAX_REPEAT = 20
TREASURE_WORD = "TREASURE"
GAME_FILE = "treasure_game.txt"
LEADERBOARD_FILE = "leaderboard.txt"


def create_game_file():
    try:
        with open(GAME_FILE, "w") as file:
            # ascending digits
            for digit in range(10):
                repeat_count = random.randint(MIN_REPEAT, MAX_REPEAT)
                file.write(str(digit) * repeat_count)

            # write treasure in middle
            file.write(" " + TREASURE_WORD + " ")

            # descending digits
            for digit in range(9, -1, -1):
                repeat_count = random.randint(MIN_REPEAT, MAX_REPEAT)
                file.write(str(digit) * repeat_count)

    except:
        print("Error creating game file")


def update_leaderboard(moves):
    try:
        leaderboard = []

        if os.path.exists(LEADERBOARD_FILE):
            with open(LEADERBOARD_FILE, "r") as file:
                for line in file:
                    parts = line.strip().split(",")
                    if len(parts) == 2:
                        score = int(parts[0])
                        name = parts[1]
                        leaderboard.append((score, name))

        if len(leaderboard) < 10 or moves < leaderboard[-1][0]:
            name = input("You made it to the leaderboard! Enter your name: ")
            leaderboard.append((moves, name))

            leaderboard.sort(key=lambda x: x[0])
            leaderboard = leaderboard[:10]

            with open(LEADERBOARD_FILE, "w") as file:
                for score, name in leaderboard:
                    file.write(str(score) + "," + name + "\n")

    except:
        print("Error updating leaderboard")


def play_game():
    try:
        with open(GAME_FILE, "r") as file:
            content = file.read()

        position = 0
        moves = 0
        treasure_index = 0

        print("Starting Treasure Hunt!")

        while treasure_index < len(TREASURE_WORD):

            print("\nWhere you want to move? [1- forward 2-backwards]")
            direction = int(input())

            print("How many characters?")
            steps = int(input())

            if direction == FORWARD:
                new_position = position + steps
            elif direction == BACKWARD:
                new_position = position - steps
            else:
                print("Invalid direction")
                continue

            if new_position < 0 or new_position >= len(content):
                print("Move out of bounds")
                continue

            position = new_position
            current_char = content[position]
            moves += 1

            print('You hit "' + current_char + '"')

            if current_char == TREASURE_WORD[treasure_index]:
                treasure_index += 1
                print("Good! Found letter:", current_char)

        print("\nYou found the TREASURE!")
        print("Total moves:", moves)

        update_leaderboard(moves)

    except:
        print("Error during game")


create_game_file()
play_game()