# Vacuum Cleaner Agent for 3 Rooms

rooms = {
    "A": "Dirty",
    "B": "Dirty",
    "C": "Dirty",
}

# Update input prompt to include C
location = input("Enter vacuum location (A/B/C): ").upper()

# Optional: Add simple validation just in case
if location not in rooms:
    print("Invalid location. Defaulting to A.")
    location = "A"

while True:
    print("\nCurrent State:")
    print("Room A:", rooms["A"])
    print("Room B:", rooms["B"])
    print("Room C:", rooms["C"])  # Added Room C
    print("Vacuum Location:", location)

    # Clean the current room
    if rooms[location] == "Dirty":
        print("Room", location, "is dirty. Cleaning...")
        rooms[location] = "Clean"
    else:
        print("Room", location, "is already clean.")

    # Check if ALL three rooms are clean
    if rooms["A"] == "Clean" and rooms["B"] == "Clean" and rooms["C"] == "Clean":
        print("\nAll rooms are clean!")
        print("Goal state reached.")
        break

    # Move to the next room in a cycle (A -> B -> C -> A)
    if location == "A":
        print("Moving from A to B...")
        location = "B"
    elif location == "B":
        print("Moving from B to C...")
        location = "C"
    elif location == "C":
        print("Moving from C to A...")
        location = "A"

print("\nFinal State:")
print("Room A:", rooms["A"])
print("Room B:", rooms["B"])
print("Room C:", rooms["C"])