import random 

print("🎮" * 20)

print('    ✌️     Rock Paper Scissors     🔥')

print("🎮" * 20)
print()

player_score = 0
computer_score = 0

while player_score < 3 and computer_score < 3:
    print("_" * 25)
    print(f"You: {player_score}     |  Computer: {computer_score}")
    print("")
    print("1️⃣  Rock 👊")
    print("2️⃣  Paper 🤚")
    print("3️⃣  Scissors ✌️")
    print("4️⃣  Fire 🔥")
    print()

    player_choice = input("Choose: ")
    print()

    if player_choice not in ["1", "2", "3", "4"]:
        print("Choose a number from 1 to 4")
        print()

        continue

    computer_choice = random.choice(["1", "2", "3", "4"])
    choices = {"1": "Rock 👊", "2": "Paper 🤚", "3": "Scissors ✌️", "4": "Fire 🔥"}
    print(f"Computer: {choices[computer_choice]}")
    print()

    if player_choice == computer_choice:
        print('Draw')
        print()

    elif (player_choice == "1" and computer_choice == "3") or \
        (player_choice == "2" and computer_choice == "1") or \
        (player_choice == "3" and computer_choice == "2") or \
        (player_choice == "4" and computer_choice in ["1", "2", "3"]):
        print("You won!")
        print()

        player_score += 1

    else:
        print("Computer won!")
        print()

        computer_score += 1

print("")
print("🎮" * 20)

print("     ✌️       Final Result       🔥     ")
print("🎮" * 20)
print()
print()

print("_" * 25)
print(f"You: {player_score}     |  Computer: {computer_score}")
print()

if player_score == 3:
    print("You are the winner!👏")
    print()

else:
    print("Computer won!😢")
    print()
    
