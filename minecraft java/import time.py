import time
import random

players = ["Red", "Blue", "Yellow", "Orange", "Green"]
user_player = "You"
all_players = players + [user_player]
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
        print("\n🟥 You are the Impostor. Eliminate everyone without getting caught!")
    else:
        print("\n🟦 You are a Crewmate. Complete tasks and watch out for the impostor!")

    print("Type `/chat` to talk, `/kill`, `/vent`, `/report`, or `/exit`.\n")

def chat():
    msg = input("🗨️  What do you say? ")
    print(f"You: {msg}")
    responder = random.choice(alive_players)
    response = random.choice([
        "I was doing tasks!",
        "Where was the body?",
        "Kinda sus...",
        "I think it's Red!",
        "Let's skip.",
        "Emergency meeting?"
    ])
    print(f"{responder}: {response}\n")

def kill():
    if not user_is_impostor:
        print("❌ You are not the impostor! You can't kill.\n")
        return

    if not alive_players:
        print("❌ No one left to kill.")
        return

    victim = random.choice(alive_players)
    alive_players.remove(victim)
    print(f"🔪 You killed {victim}!\n")

    if len(alive_players) <= 1:
        print("💀 Everyone is dead. You win as the impostor!")
        global game_over
        game_over = True

def vent():
    if not user_is_impostor:
        print("❌ You are not the impostor! You can't vent.\n")
        return
    print("🌀 You vented into another room... sneaky!\n")

def report():
    print("🚨 You reported a dead body. Discussion starts!\n")
    time.sleep(1)
    accused = random.choice(alive_players)
    print(f"{accused} was acting suspicious...")
    time.sleep(1)
    vote_out = random.choice(alive_players)
    print(f"🗳️ Players voted out: {vote_out}")
    alive_players.remove(vote_out)

    if user_is_impostor and vote_out == user_player:
        print("❌ You were the impostor. Crewmates win!")
        global game_over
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
        command = input("🔹 Command (/chat /kill /vent /report /exit): ").strip().lower()

        if command == "/chat":
            chat()
        elif command == "/kill":
            kill()
        elif command == "/vent":
            vent()
        elif command == "/report":
            report()
        elif command == "/exit":
            print("👋 Exiting game.")
            break
        else:
            print("⚠️ Invalid command.\n")

main_game()