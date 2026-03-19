import time
import random

players = ["Red", "Blue", "Yellow", "Orange", "Green"]
user_player = "You"
alive_players = players.copy()
user_is_impostor = random.choice([True, False])
game_over = False

def game_start():
    print("🔺 Among Us: Terminal Edition\n")
    print("There is 1 Impostor among us...\n")
    time.sleep(1)
    print("Game starting in:")
    for i in range(5, 0, -1):
        print(i)
        time.sleep(1)

    if user_is_impostor:
        print("\n🟥 You are the Impostor. You can 'kill' or 'vent'. Be sneaky!")
    else:
        print("\n🟦 You are a Crewmate. Chat normally and stay alert!")
    print("Type '/report' to report a dead body or '/exit' to quit.\n")

def chat_response():
    responder = random.choice(alive_players)
    responses = [
        "I was doing tasks!",
        "Where was the body?",
        "Kinda sus...",
        "I think it's Red!",
        "Let's skip.",
        "Emergency meeting?"
    ]
    response = random.choice(responses)
    print(f"{responder}: {response}\n")
# this is how the chat works

def kill():
    global game_over
    if not user_is_impostor:
        print("❌ You are not the impostor! You can't kill.\n")
        return
    if not alive_players:
        print("❌ No one left to kill.\n")
        return
    victim = random.choice(alive_players)
    alive_players.remove(victim)
    print(f"🔪 You killed {victim}!\n")
    if len(alive_players) <= 1:
        print("💀 Everyone is dead. You win as the impostor!")
        game_over = True

def vent():
    if not user_is_impostor:
        print("❌ You are not the impostor! You can't vent.\n")
        return
    print("🌀 You vented into another room... sneaky!\n")

def report():
    global game_over
    if not alive_players:
        print("No dead bodies to report.\n")
        return
    print("🚨 You reported a dead body! Meeting starts.\n")
    time.sleep(1)
    accused = random.choice(alive_players)
    print(f"{accused} was acting suspicious...")
    time.sleep(1)
    vote_out = random.choice(alive_players)
    print(f"🗳️ Players voted out: {vote_out}")
    alive_players.remove(vote_out)

    if user_is_impostor and vote_out == user_player:
        print("❌ You were the impostor. Crewmates win!")
        game_over = True
    elif not user_is_impostor and vote_out == user_player:
        print("☠️ You were not the impostor. Game over.")
        game_over = True
    elif user_is_impostor and len(alive_players) <= 1:
        print("😈 The impostor wins!")
        game_over = True
    else:
        print("Game continues...\n")

def main_game():
    game_start()

    while not game_over:
        user_input = input("You: ").strip().lower()

        if user_input == "":
            print("⚠️ Please type something!\n")
            continue
        elif user_input == "/exit":
            print("👋 Exiting game.")
            break
        elif user_input == "/report":
            report()
        elif user_input == "kill":
            kill()
        elif user_input == "vent":
            vent()
        else:
            print(f"You: {user_input}")
            chat_response()

main_game()