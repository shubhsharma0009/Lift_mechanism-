 # Number of elevators
elevators = [0, 0]   # both start at floor 0 (ground floor)

while True:
    print("\nCurrent Elevator Positions:", elevators)

    src = int(input("Enter your current floor: "))
    dest = int(input("Enter destination floor: "))

    # Find nearest elevator
    nearest = 0
    min_distance = abs(elevators[0] - src)

    for i in range(1, len(elevators)):
        dist = abs(elevators[i] - src)
        if dist < min_distance:
            min_distance = dist
            nearest = i

    print("Elevator", nearest + 1, "is coming...")

    # Move to source
    elevators[nearest] = src
    print("Reached floor", src)

    # Move to destination
    elevators[nearest] = dest
    print("Going to floor", dest)

    print("Arrived at floor", dest)

    choice = input("Continue? (y/n): ")
    if choice == 'n':
        break
