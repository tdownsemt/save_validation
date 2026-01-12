import random

DEBUG = True

def make_enemy(name, hp, atk, defense, exp, gold, abilities=("Fight",)):
    return {
        "name" : name,
        "max_hp": hp,
        "hp" : hp,
        "atk" : atk, 
        "def" : defense, 
        "exp" : exp,
        "gold" : gold,
        "abilities" : abilities
        
    }

def calculate_damage(attacker, defender):
    raw = attacker["atk"] + random.randint(-1, 1)
    damage = max(1, raw - defender["def"])
    return damage

def attack(attacker, defender):
    damage = calculate_damage(attacker, defender)
    defender["hp"] = max(0, defender["hp"] - damage)

    print (f'{attacker["name"]} uses {attacker["abilities"][0]}!')
    print (f'{defender["name"]} takes {damage} damage.')
    if DEBUG:
        print (f'{defender["name"]} HP: {defender["hp"]}/{defender["max_hp"]}\n')  #debug mode HP indicator, will remove post v1

def battle(hero, enemy):
    print(f'A wild {enemy["name"]} appears!')
    while hero["hp"] > 0 and enemy["hp"] > 0:
        print("1. Fight\n" "2. Item\n")
        choice = input("What do you choose?\n").strip()
        if DEBUG:
            print(f"[DEBUG] choice = '{choice}'")
        if choice == "1":  
            attack(hero, enemy)
            if enemy["hp"] == 0:
                print(f'You have slain the  {enemy["name"]}!')
                hero["gold"] += enemy["gold"]
                print(f'You were rewarded  {enemy["gold"]} gold pieces! ')
                hero["exp"] += enemy["exp"]
                print(f'You received {enemy["exp"]} experience for your victory. ')
                return True
            else:
                attack(enemy, hero)
                if hero["hp"] == 0:
                    
                    print(f'You were slain by a {enemy["name"]}! ')
                    return False
        elif choice == "2": # add item dictionary post v1.
            while hero["potions"] > 0:
                print('You used a potion.')
                hero["potions"] -= 1
                hero["hp"] = min(hero["hp"] + 4, hero["max_hp"])
                print(f'{hero["hp"]} / {hero["max_hp"]}')
                attack(enemy, hero)
                break
            else:
                print("You do not have any potions to use.")
        else:
            print("Invalid selection. Please select again.\n")
                
            



# --- DATA ---
hero = {
    "name" : "Builder",
    "max_hp" : 30,
    "hp" : 30, 
    "atk" : 3,
    "def" : 2,
    "abilities" : ("Fight", "Item"),
    "potions" : 2,
    "gold" : 0,
    "exp" : 0
}

enemy = make_enemy("Blue Slime", 8, 1, 1, 2, 2)  # exp is tracked but not used yet


hero_win = battle(hero, enemy)

if DEBUG:
    print("End of test exchange.")
    print(f'Hero HP: {hero["hp"]} / {hero["max_hp"]}')
    print ("Potions:" ,hero["potions"])
    print("Gold: ", hero["gold"])
    print("Experience: ", hero["exp"])
    print(f'Enemy HP: {enemy["hp"]} / {enemy["max_hp"]}')