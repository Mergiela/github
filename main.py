# Come Fly With Me Project

seats = ["Open"] * 20


def display_seats():
    print("\nSeat Chart:")
    for i in range(20):
        print(f"Seat {i + 1}: {seats[i]}")
    print()


def buy_seat():
    while True:
        display_seats()

        choice = input("Enter seat number (1-20) or 'q' to quit: ")

        if choice.lower() == 'q':
            break

        if not choice.isdigit():
            print("Invalid input.")
            continue

        seat_num = int(choice) - 1

        if seat_num < 0 or seat_num >= 20:
            print("Seat does not exist.")
            continue

        if seats[seat_num] == "Taken":
            print("Seat already taken.")
            continue

        # First Class Seats (1–5)
        if seat_num < 5:
            print("This is First Class. Fee is $50.")

        # Emergency Seats (16–20)
        if seat_num >= 15:
            confirm = input("This is an emergency seat. Can you assist in an emergency? (yes/no): ")
            if confirm.lower() != "yes":
                print("You cannot select this seat.")
                continue

        # Mark seat as taken
        seats[seat_num] = "Taken"
        print(f"Seat {seat_num + 1} successfully purchased!")


# Run program
print("Welcome to Come Fly With Me ✈️")
buy_seat()
print("Thank you for flying!")