import time
import random

# Global variables
players = ["Red", "Blue", "Yellow", "Orange", "Green"]
alive_players = players.copy()
user_player = "You"
user_is_impostor = False
game_over = False
mode = "Single-player"

# Utility functions
def slow_print(text, delay=0.5):
    for line in text.split("\n"):
        print(line)
        time.sleep(delay)

# Main Menu
def main_menu():
    print("🔺 Welcome to Among Us: Terminal Edition")
    print("1. Play Single Player")
    print("2. Play Multiplayer (simulated)")
    print("3. Exit")
    choice = input("Choose an option (1-3): ").strip()
    if choice == "1":
        start_game("Single-player")
    elif choice == "2":
        start_game("Multiplayer")
    elif choice == "3":
        print("👋 Thanks for playing!")
        exit()
    else:
        print("❌ Invalid choice.\n")
        main_menu()

# Game Start
def start_game(selected_mode):
    global alive_players, user_is_impostor, game_over, mode
    alive_players = players.copy()
    game_over = False
    user_is_impostor = random.choice([True, False])
    mode = selected_mode

    print(f"\n🎮 Starting {mode} game...\n")
    time.sleep(1)
    print("There is 1 Impostor among us...\n")
    time.sleep(1)
    for i in range(5, 0, -1):
        print(i)
        time.sleep(0.5)

    if user_is_impostor:
        print("\n🟥 You are the Impostor. Use 'kill' and 'vent' carefully!")
    else:
        print("\n🟦 You are a Crewmate. Complete tasks and survive!")
    print("Type messages to chat. Use 'kill', 'vent', '/report', or '/exit'.\n")

    game_loop()

# Game Loop
def game_loop():
    global game_over
    while not game_over:
        user_input = input("You: ").strip().lower()

        if user_input == "":
            continue
        elif user_input == "/exit":
            print("👋 Exiting to main menu.\n")
            main_menu()
            break
        elif user_input == "/report":
            report_meeting()
        elif user_input == "kill":
            attempt_kill()
        elif user_input == "vent":
            attempt_vent()
        else:
            simulate_chat(user_input)

# Chat
def simulate_chat(user_msg):
    print(f"You: {user_msg}")
    npc = random.choice(alive_players)
    reply = random.choice([
        "I was in Electrical.",
        "Where was the body?",
        "You're kinda sus...",
        "I'm skipping vote.",
        "I saw someone vent!",
        "Not me, I was with Red!"
    ])
    time.sleep(0.7)
    print(f"{npc}: {reply}\n")

# Kill
def attempt_kill():
    global game_over
    if not user_is_impostor:
        print("❌ You can't kill, you're not the impostor.\n")
        return
    if not alive_players:
        print("❌ No one left to kill!\n")
        return

    victim = random.choice(alive_players)
    alive_players.remove(victim)
    print(f"🔪 You silently eliminated {victim}.\n")

    if len(alive_players) <= 1:
        print("😈 You eliminated everyone. Impostor wins!")
        game_over = True

# Vent
def attempt_vent():
    if not user_is_impostor:
        print("❌ Only impostors can vent.\n")
    else:
        print("🌀 You vent into another room. No one saw you...\n")

# Report
def report_meeting():
    global game_over
    print("🚨 Emergency meeting!\n")
    time.sleep(1)

    suspect = random.choice(alive_players)
    print(f"Discussion: Who's the impostor? {suspect} seems suspicious...\n")
    time.sleep(1)

    voted_out = random.choice(alive_players)
    alive_players.remove(voted_out)
    print(f"🗳️ {voted_out} was ejected.\n")

    if user_is_impostor and voted_out == user_player:
        print("❌ You were the impostor. Crewmates win!")
        game_over = True
    elif not user_is_impostor and voted_out == user_player:
        print("☠️ You were innocent. Game over.")
        game_over = True
    elif user_is_impostor and len(alive_players) <= 1:
        print("😈 You outsmarted them all. Impostor wins!")
        game_over = True
    else:
        print("Game continues...\n")

# Start the game
main_menu()