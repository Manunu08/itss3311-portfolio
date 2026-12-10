# ITSS 3311 - Escape the classroom 
# Name: Manushree Mani

name = str(input("Enter your name: "))
print("Welcome to Escape the Classroom ", name, "!")
print("The door is locked and the bell will ring soon")
print("Find the key and escape before the time runs out")
print()

descriptions = {
    "classroom": "empty desks and a whiteboard",
    "hallway" : "a long hallway. the exit door is locked",
    "supply closet" : "shelves full of old supplies"
}

exits  = {
    "classroom" : ["hallway"],
    "hallway" : ["classroom", "supply closet"],
    "supply closet" : ["hallway"]
}

items = {
    "classroom" : "flashlight",
    "hallway" : "",
    "supply closet" : "key"
}

location  = "classroom"
inventory = []
min_left = 15
escaped = "N"
quit = "N"

print("You are in the ", location, ".")
print(descriptions[location])
print("you have ", min_left, " minutes")
print()

while escaped == "N" and min_left > 0 and quit != "Y":
    print(f"location: {location} and Minutes left {min_left}")
    print("What do you want to do?")
    print("1. look around")
    print("2. pick something up")
    print("3. go to another room")
    print("4. check inventory")
    print("5. try the exit door")
    print("6. give up")
    choice = int(input("Enter your choice (1-6): "))
    print()

    if choice == 1:
        min_left = min_left - 1
        if location == "supply closet" and "flashlight" not in inventory:
            print("it is pitch dark and you need light")
            print()
        else:
            print(descriptions[location])
            if items[location] != "" and items[location] not in inventory:
                print(f"you see a {items[location]}")
                print()

    elif choice == 2:
        min_left = min_left - 1
        item = items[location]
        if location == "supply closet" and "flashlight" not in inventory:
            print("it's too dark to see anything")
        elif item == "" or item in inventory:
            print("there is nothing to pick up here")
        else:
            inventory.append(item)
            print(f"you picked up the {item}")

    elif choice == 3:
        min_left = min_left - 1
        print("where to?")
        num = 1
        for room in exits[location]:
            print(f"{num}. {room}")
            num = num + 1
        dest = input("enter your choice: ")
        try:
            dest_num = int(dest)
            if 1 <= dest_num <= len(exits[location]):
                location = exits[location][dest_num - 1]
                print(f"you walked to the {location}")
            else:
                print("there is no room with that number")
        except ValueError:
            print("enter a number")

    elif choice == 4:
            if len(inventory) == 0:
                print("you are carrying nothing")
            else:
                print(f"you are carrying {inventory}")

    elif choice == 5:
        min_left = min_left - 1
        if location != "hallway":
            print("there is no exit door here")
        elif "key" in inventory:
            escaped = "Y"
            print("the key turns and the door swings open!")
        else:
            print("the door is locked and you need a key")

    elif choice == 6:
        quit = "Y"
        print("You sat down and gave up and a monster came and ate you")

    else:
        print("invalid choice and try again")
        print()


print("---------- END OF GAME ----------")
if escaped == "Y":
    print("***** YOU ESCAPED *****")
    print(f"you finished the game with {min_left} minutes left")
    print(f"your score is {min_left * 10}")
elif min_left <= 0:
    print("the bell rang you are still stuck in school")
    print("the night turned dark and a monster ate you")
elif quit == "Y":
    print("you gave up")
    print("the night turned dark and a monster ate you")

print()
print(f"thanks for playing, {name}!")
