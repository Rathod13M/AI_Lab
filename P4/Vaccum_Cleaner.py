
def vacuum_agent(location, status_A, status_B):
    if location == "A" and status_A == "Dirty":
        return "SUCK"
    elif location == "B" and status_B == "Dirty":
        return "SUCK"
    elif status_A == "Dirty":
        return "LEFT"
    elif status_B == "Dirty":
        return "RIGHT"
    else:
        return "NO-OP"


def vacuum_simulation(location, status_A, status_B):
    print("\nInitial Environment:")
    print("Location:", location)
    print("Room A:", status_A)
    print("Room B:", status_B)

    while True:
        action = vacuum_agent(location, status_A, status_B)

        if action == "NO-OP":
            print("\nAction:", action)
            break

        if action == "SUCK":
            if location == "A":
                status_A = "Clean"
            else:
                status_B = "Clean"

        elif action == "LEFT":
            location = "A"

        elif action == "RIGHT":
            location = "B"

        print("\nAction:", action)
        print("Location:", location)
        print("Room A:", status_A)
        print("Room B:", status_B)

    print("\nFinal Environment:")
    print("Location:", location)
    print("Room A:", status_A)
    print("Room B:", status_B)


def main():
    location = input("Enter initial location (A/B): ").strip().upper()
    status_A = input("Enter Room A status (Clean/Dirty): ").strip().capitalize()
    status_B = input("Enter Room B status (Clean/Dirty): ").strip().capitalize()

    if location not in ["A", "B"]:
        print("Invalid location!")
        return

    if status_A not in ["Clean", "Dirty"] or status_B not in ["Clean", "Dirty"]:
        print("Invalid room status!")
        return

    vacuum_simulation(location, status_A, status_B)


if __name__ == "__main__":
    main()
