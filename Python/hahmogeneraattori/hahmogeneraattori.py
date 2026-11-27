import random

def roll_dice():
    return sum(random.randint(1, 6) for _ in range(3))

def create_character():
    races = ["Human", "Elf", "Dwarf", "Halfling", "Orc"]
    classes = ["Warrior", "Wizard", "Priest", "Rogue", "Ranger"]

    race = random.choice(races)
    char_class = random.choice(classes)

    stats = {
        "Strength": roll_dice(),
        "Dexterity": roll_dice(),
        "Constitution": roll_dice(),
        "Intelligence": roll_dice(),
        "Wisdom": roll_dice(),
        "Charisma": roll_dice()
    }

    print("--- GENERATED RPG CHARACTER ---")
    print(f"Race:  {race}")
    print(f"Class: {char_class}")
    print("\nAttributes:")
    for stat, value in stats.items():
        print(f"  {stat:<14}: {value}")
    print("-------------------------------")

if __name__ == "__main__":
    create_character()
