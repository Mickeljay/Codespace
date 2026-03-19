# Crafting system in Python

# Define some basic items
items = {
    'wood': 5,
    'stone': 3,
    'stick': 2,
    'iron': 0
}

# Crafting recipes
recipes = {
    'wooden_sword': {'wood': 2, 'stick': 1},
    'stone_pickaxe': {'stone': 3, 'stick': 2},
}

def craft(item):
    if item in recipes:
        recipe = recipes[item]
        for ingredient, amount in recipe.items():
            if items.get(ingredient, 0) < amount:
                print(f"Not enough {ingredient} to craft {item}")
                return False
        # If all ingredients are available
        for ingredient, amount in recipe.items():
            items[ingredient] -= amount  # Deduct the ingredients used
        print(f"You crafted a {item}!")
        return True
    else:
        print(f"Recipe for {item} not found.")
        return False

def show_inventory():
    print("Your inventory:")
    for item, quantity in items.items():
        print(f"{item}: {quantity}")

# Main loop
def main():
    while True:
        show_inventory()
        craft_choice = input("Enter an item to craft (or 'exit' to quit): ")
        
        if craft_choice == 'exit':
            break
        else:
            craft(craft_choice)

if __name__ == "__main__":
    main()