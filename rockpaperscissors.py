import random
def check_winner(player, computer):
    if computer == player:
        return "Tie"
    elif (computer == "rock" and player == "paper") or \
        (computer == "paper" and player == "scissors") or \
        (computer == "scissors" and player == "rock"):
            return "player"
    else:
        "computer"

print("Welcome to the RPS! You have 3 lives")

player_score = 0
computer_score = 0
while player_score < 3 and computer_score < 3:
    player = input("Choose: ")
    if player not in ["rock", "paper", "scissors"]:
        print("Try again")
        continue
    computer = random.choice(["rock", "paper", "scissors"])
    print("computer chose: ", computer)
    result = check_winner(computer, player)
    if result == "player":
        print("You won this round")
        player_score += 1
    elif result == "computer":
        print("You lost this round")
        computer_score += 1
    else:
        print("Tie")
    print(f"scores-You: {player_score}  computer: {computer_score}")

if player_score == 3:
    print("You won the game")
else:
    print("Computer won the game")

even = 0
odd = 0

for i in range(1, 57):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even nums: ", even)
print("odd nums: ", odd)

for i in range(1, 11):
    print(f"1 x {i} = {1 * i}")