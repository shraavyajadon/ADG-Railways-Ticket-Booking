# main.py

from routes import ROUTES, get_cities, get_distance
from fare import TRAIN_TYPES, CLASSES
from fare import calculate_passenger_fare, apply_promo


def get_number(prompt, minimum=None):
    """Accept a valid number from the user."""

    while True:
        try:
            value = float(input(prompt))

            if value != value or value in (float("inf"), float("-inf")):
                print("Please enter a valid finite number.")
                continue

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_integer(prompt, minimum=None):
    """Accept a whole number from the user."""

    while True:
        try:
            value = int(input(prompt))

            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
                continue

            return value

        except ValueError:
            print("Please enter a whole number.")


def get_choice(prompt, options):
    """Display options and accept a valid selection."""

    while True:
        print(prompt)

        for number, option in enumerate(options, start=1):
            print(f"{number}. {option}")

        choice = get_integer("Enter your choice: ", 1)

        if choice <= len(options):
            return options[choice - 1]

        print("Invalid selection. Please choose from the list.")
def select_route():
    """Ask the user to select a source and destination."""

    cities = get_cities()

    print("\nAVAILABLE CITIES")
    source = get_choice("Select your departure city:", cities)

    destinations = [city for city in cities if city != source]
    destination = get_choice("Select your destination:", destinations)

    distance = get_distance(source, destination)

    print(f"\nRoute: {source} -> {destination}")
    print(f"Distance: {distance} km")

    return source, destination, distance


def select_train():
    """Let the user choose a train type."""

    train_type = get_choice(
        "\nSELECT TRAIN TYPE:",
        list(TRAIN_TYPES.keys())
    )

    details = TRAIN_TYPES[train_type]

    print(f"Speed: {details['speed']} km/hr")
    print(f"Premium multiplier: {details['premium']}")
    print(f"Surcharge: Rs. {details['surcharge']}")

    return train_type


def select_class():
    """Let the user choose a travel class."""

    travel_class = get_choice(
        "\nSELECT TRAVEL CLASS:",
        list(CLASSES.keys())
    )

    details = CLASSES[travel_class]

    print(f"Fare multiplier: {details['multiplier']}")
    print(f"Free baggage allowance: {details['free_baggage']} kg")
    return travel_class
def get_passenger_details(passenger_number):
    """Collect details for one passenger."""

    print(f"\n--- PASSENGER {passenger_number} ---")

    while True:
        name = input("Enter passenger name: ").strip()
        if name:
            break

        print("Name cannot be empty.")

    age = get_integer("Enter age: ", 0)

    while True:
        baggage = get_number("Enter baggage weight (kg): ", 0)

        if baggage > 0:
            break

        print("Baggage weight must be greater than zero.")

    return {
        "name": name,
        "age": age,
        "baggage": baggage
    }


def calculate_booking_fares(passenger_count, distance, train_type, travel_class):
    """Calculate and display the fare for every passenger."""

    passenger_fares = []
    subtotal = 0

    for number in range(1, passenger_count + 1):
        passenger = get_passenger_details(number)

        result = calculate_passenger_fare(
            passenger["age"],
            distance,
            train_type,
            travel_class,
            passenger["baggage"]
        )

        passenger["fare"] = result["final_fare"]
        passenger_fares.append(passenger)
        subtotal += result["final_fare"]

        print(f"\nFare for {passenger['name']}:")
        print(f"Base fare: Rs. {result['base_fare']:.2f}")
        print(f"Excess baggage charge: Rs. {result['baggage_charge']:.2f}")
        print(f"Final passenger fare: Rs. {result['final_fare']:.2f}")

    return passenger_fares, round(subtotal, 2)
def apply_booking_discount(subtotal):
    """Ask for a promo code and calculate the discounted total."""

    print("\nPROMOTIONAL OFFERS")
    print("ADG20 - Get 20% off")
    print("WINTER500 - Get Rs. 500 off")
    print("Press Enter to skip.")

    code = input("Enter promo code: ").strip().upper()

    if not code:
        print("No promo code applied.")
        return subtotal

    if code not in ("ADG20", "WINTER500"):
        print("Invalid promo code. No discount applied.")
        return subtotal

    discounted_total = apply_promo(subtotal, code)

    print(f"Promo code {code} applied successfully!")
    print(f"Discount: Rs. {subtotal - discounted_total:.2f}")

    return discounted_total


def display_ticket(source, destination, distance, train_type,
                   travel_class, passengers, subtotal, final_total):

    print("\n" + "=" * 45)
    print("          RAILWAY BOOKING TICKET")
    print("=" * 45)

    print(f"From          : {source}")
    print(f"To            : {destination}")
    print(f"Distance      : {distance} km")
    print(f"Train         : {train_type}")
    print(f"Travel Class  : {travel_class}")

    print("\nPASSENGER DETAILS")
    print("-" * 45)

    for number, passenger in enumerate(passengers, start=1):
        print(f"{number}. {passenger['name']}")
        print(f"   Age: {passenger['age']}")
        print(f"   Baggage: {passenger['baggage']} kg")
        print(f"   Fare: Rs. {passenger['fare']:.2f}")

    print("-" * 45)
    print(f"Subtotal      : Rs. {subtotal:.2f}")
    print(f"Final Amount  : Rs. {final_total:.2f}")
    print("=" * 45)
    print("       THANK YOU FOR BOOKING!")
    print("=" * 45)


def main():
    """Run the railway ticket booking application."""

    print("=" * 45)
    print("       RAILWAY TICKET BOOKING SYSTEM")
    print("=" * 45)

    source, destination, distance = select_route()

    train_type = select_train()
    travel_class = select_class()

    passenger_count = get_integer(
        "\nEnter number of passengers: ", 1
    )

    passengers, subtotal = calculate_booking_fares(
        passenger_count,
        distance,
        train_type,
        travel_class
    )

    final_total = apply_booking_discount(subtotal)

    display_ticket(
        source,
        destination,
        distance,
        train_type,
        travel_class,
        passengers,
        subtotal,
        final_total
    )


if __name__ == "__main__":
    main()