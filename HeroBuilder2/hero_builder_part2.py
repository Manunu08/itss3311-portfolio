# Manushree Mani, 10/12/2026, this program uses the re library, is an extension of the hero_builder program 
# and incorporates file-based saving for a single hero

import re
import random

def create_hero(name, role = "Warrior"):
    return f"{name} the {role}"

def roll_damage(weapon, bonus=0):
    base = random.randint(1,10)
    total = base + bonus
    return total, f"{weapon} deals {base} + {bonus} bonus = {total} damage!"

def level_up(current_level, xp_earned = 50):
    xp_needed = current_level * 100
    if xp_earned >= xp_needed:
        return current_level + 1 
    else:
        return current_level

def is_valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]+", name))

def is_valid_id(code):
    return bool(re.fullmatch(r"[A-Za-z]{3}[0-9]{3}", code))

def is_valid_email(email):
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email))

loaded = False
try:
    with open("hero_save.txt", "r") as f:
        line = f.read()

    choice = input("Saved hero found. Load it? (Y/N): ")

    if choice.upper() == "Y":
        # this line of code splits the saved comma-separated values into separate variables
        name, role, hero_id, email = line.strip().split(",")

        print(f"Welcome back, {name}!")
        print(f"Hero ID: {hero_id}")
        print(f"Guild email: {email}")
        print(f"{name} the {role} has entered the realm!")

        loaded = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

if not loaded:
    name = input("Enter hero name: ")

    while not is_valid_name(name):
        print("Invalid name (letters and spaces only) Try again.")
        name = input("Enter hero name: ")

    hero_id = input(
        "Enter hero ID (3 letters + 3 digits, ex: ZAR123): "
    )

    while not is_valid_id(hero_id):
        print("Invalid hero ID (use exactly 3 letters followed by 3 digits).")
        hero_id = input(
            "Enter hero ID (3 letters + 3 digits, ex: ZAR123): "
        )

    email = input("Enter guild email: ")

    while not is_valid_email(email):
        print("Invalid email. Try again.")
        email = input("Enter the guild email: ")

    description = create_hero(name)
    print(f"{description} has entered the realm!")

    with open("hero_save.txt", "w") as f:
        f.write(f"{name},Warrior,{hero_id},{email}")

    print("Hero saved!")