#Manushree Mani, 9/21/26, this program asks the user for a name to check the gradebook, and ask the user for more details if the name is not found
contacts = {
    "Maria": [60, 70, 80],
    "Jordan": [60, 70, 80],
    "Ava": [60, 70, 80]
}
print()
print()
print()
name = input("Enter a name to look up: ")
if name in contacts:
    print(f"name: {contacts[name]}")
    scores = contacts[name]
else:
    print(f"name: {name} is not in your contacts list")
    addition = input("Would you like to add this student? Y/N ")
    if addition == "Y" or addition == "y":
        grades = input("Enter their grades seperated by commas (Ex: 70,80,90 )")
        pieces = grades.split(",") #the split() function splits the list in substrings which are later turned into integers
        scores = []
        for each in pieces:
            
            scores.append(int(each.strip()))
        contacts[name] = scores
    else:
        print("okay nevermind :(")
        exit()

avg = sum(scores)/len(scores)
highest = max(scores)

aboveAvg = 0
for score in scores:
    if score > avg:
        aboveAvg += 1

sortedScores = sorted(scores, reverse=True)

print(name + ": " + str(scores))
print(f"average: {avg}")
print(f"highest: {highest}")
print(f"scores above average: {aboveAvg}")
print(f"sorted from highest to lowest: {sortedScores}")