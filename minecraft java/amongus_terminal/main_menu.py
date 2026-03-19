import os

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

def main_menu():
    clear()
    print("🔺 Among Us: Terminal Edition")
    print("1. Single Player")
    print("2. Multiplayer (Host)")
    print("3. Multiplayer (Join)")
    print("4. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == '1':
        os.system("python singleplayer.py")
    elif choice == '2':
        os.system("python server.py")
    elif choice == '3':
        os.system("python client.py")
    elif choice == '4':
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice.")
        main_menu()

if __name__ == "__main__":
    main_menu()