import time
import random

# Welcome + Game Start
def game_start():
    print("🔺 Among Us: Terminal Chat Edition\n")
    print("There is 1 Impostor among us...")
    time.sleep(1)
    print("Game starting in:")
    for i in range(5, 0, -1):
        print(i)
        time.sleep(1)
    print("\n✅ You are a Crewmate.")
    print("Complete your tasks and stay alive!\n")
    time.sleep(1)

# Chat with NPCs
def chat_loop():
    players = ["Red", "Blue", "Yellow", "Orange", "Green"]
    impostor = random.choice(players)
    print("💬 Enter chat messages below. Type `/report` to report a body.")
    print("Type `/exit` to end the game.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input == "":
            print("⚠️ Please type something!")
            continue

        if user_input.lower() == "/exit":
            print("👋 Game ended. Thanks for playing!")
            break

        if user_input.lower() == "/report":
            print("🚨 You reported a dead body!")
            print("Meeting started. Players are chatting...\n")
            time.sleep(1)

            for i in range(3):
                speaker = random.choice(players)
                line = random.choice([
                    f"{speaker}: I saw someone vent!",
                    f"{speaker}: Where was the body?",
                    f"{speaker}: I was doing tasks in Admin.",
                    f"{speaker}: Kinda sus not gonna lie.",
                    f"{speaker}: Let's vote!",
                    f"{speaker}: Skip for now."
                ])
                print(line)
                time.sleep(1)

            print(f"\n🗳️ Voting... The impostor was {impostor}!")
            print("✅ Crewmates win!\n")
            break

        else:
            print(f"You: {user_input}")
            npc = random.choice(players)