import random
import time

players = ["Red", "Blue", "Yellow", "Orange", "Green"]
alive = players.copy()
user_is_impostor = random.choice([True, False])
game_over = False

def intro():
    print("🔺 Among Us - Single Player Mode\n")
    for i in range(3, 0, -1):
        print(f"Starting in {i}")
        time.sleep(1)
    print()
    if user_is_impostor:
        print("🟥 You are the Impostor!")
    else:
        print("🟦 You are a Crewmate.")
    print("Type normal chat, or use: kill, vent, /report, /exit\n")

def chat_response():
    name = random.choice(alive)
    lines = ["Where?", "I was in Medbay.", "Anyone sus?", "I saw Red vent!", "Let's skip."]
    print(f"{name}: {random.choice(lines)}\n")

def kill():
    global game_over
    if not user_is_impostor:
        print("❌ You're not the impostor.\n")
        return
    victim = random.choice(alive)
    alive.remove(victim)
    print(f"🔪 You killed {victim}!\n")
    if len(alive) <= 1:
        print("😈 You eliminated everyone. You win!")
        game_over = True

def vent():
    if user_is_impostor:
        print("🌀 You vent silently...\n")
    else:
        print("❌ Only impostors can vent.\n")

def report():
    global game_over
    print("🚨 Meeting called!")
    time.sleep(1)
    out = random.choice(alive)
    alive.remove(out)
    print(f"🗳️ Voted out: {out}")
    if out == "You":
        if user_is_impostor:
            print("❌ You were the impostor. Crewmates win!")
        else:
            print("☠️ You were not the impostor. Game over.")
        game_over = True
    elif user_is_impostor and len(alive) <= 1:
        print("😈 Impostor wins!")
        game_over = True
    else:
        print("Game continues...\n")

def game():
    intro()
    while not game_over:
        msg = input("You: ").lower().strip()
        if msg == "kill":
            kill()
        elif msg == "vent":
            vent()
        elif msg == "/report":
            report()
        elif msg == "/exit":
            print("👋 Exiting game.")
            break
        else:
            print(f"You: {msg}")
            chat_response()

if __name__ == "__main__":
    game()