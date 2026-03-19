import random
import time

# Setup
players = ["Red", "Blue", "Yellow", "Orange", "Green"]
crewmates = players.copy()
impostor = random.choice(players)
tasks_completed = 0
total_tasks = 3

print("🔺 Game Starting...\n")
time.sleep(1)
print("There is 1 impostor among us.\n")
time.sleep(1)

print("Players:")
for player in players:
    print("-", player)
time.sleep(1.5)

# Game loop
while True:
    print("\n🔧 Task Phase")
    time.sleep(1)
    
    # Simulate task
    if tasks_completed < total_tasks:
        tasks_completed += 1
        print(f"You completed a task! ({tasks_completed}/{total_tasks})")
    else:
        print("All tasks completed! ✅")
        print("Crewmates win!")
        break

    # Random chance of kill
    if random.random() < 0.4 and len(crewmates) > 2:
        victim = random.choice([p for p in crewmates if p != impostor])
        crewmates.remove(victim)
        print(f"⚠️ Body reported! {victim} was found dead!")
    else:
        print("No bodies found. Emergency meeting called!")
    
    # Voting phase
    print("\n🗳️ Voting Time!")
    votes = {}
    for player in crewmates:
        if player != impostor:
            vote = random.choice([p for p in crewmates if p != player])
        else:
            # Impostor votes randomly to confuse
            vote = random.choice(crewmates)
        votes[vote] = votes.get(vote, 0) + 1

    # Count votes
    voted_out = max(votes, key=votes.get)
    print(f"\n🚀 {voted_out} was ejected.")
    if voted_out == impostor:
        print("✅ The impostor was ejected. Crewmates win!")
        break
    else:
        crewmates.remove(voted_out)
        print("❌ That was not the impostor.")

    time.sleep(2)

    # Check if only 1 crewmate and 1 impostor remain
    if len(crewmates) <= 2:
        print(f"\n💀 The impostor ({impostor}) wins! Too few crewmates remain.")
        break