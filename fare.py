# fare.py

TRAIN_TYPES = {
    "Superfast": {"speed": 120, "premium": 1.50, "surcharge": 100},
    "Express": {"speed": 110, "premium": 1.25, "surcharge": 50},
    "Fast Passenger": {"speed": 90, "premium": 1.00, "surcharge": 0}
}

CLASSES = {
    "Sleeper": {"multiplier": 1.0, "free_baggage": 20},
    "AC 3-Tier": {"multiplier": 1.5, "free_baggage": 30},
    "AC 2-Tier": {"multiplier": 2.0, "free_baggage": 40}
}


def calculate_base_fare(distance):
    """Calculate base fare using the distance slabs."""

    fare = 100

    if distance <= 100:
        fare += distance * 1.00
    elif distance <= 300:
        fare += 100 * 1.00
        fare += (distance - 100) * 0.80
    else:
        fare += 100 * 1.00
        fare += 200 * 0.80
        fare += (distance - 300) * 0.60

    return fare


def calculate_passenger_fare(age, distance, train_type, travel_class, baggage):
    """Calculate the complete fare for one passenger."""

    base_fare = calculate_base_fare(distance)

    # Step 1: Base fare
    fare = base_fare

    # Step 2: Senior citizen discount
    if age > 60:
        fare *= 0.60

    # Step 3: Train premium
    fare *= TRAIN_TYPES[train_type]["premium"]

    # Step 4: Class multiplier
    fare *= CLASSES[travel_class]["multiplier"]

    # Step 5: Excess baggage charge
    free_limit = CLASSES[travel_class]["free_baggage"]
    excess_baggage = max(0, baggage - free_limit)
    baggage_charge = excess_baggage * 15
    fare += baggage_charge

    # Step 6: Train surcharge
    fare += TRAIN_TYPES[train_type]["surcharge"]

    return {
        "base_fare": base_fare,
        "baggage_charge": baggage_charge,
        "final_fare": round(fare, 2)
    }


def apply_promo(subtotal, promo_code):
    """Apply a valid promotional discount."""

    code = promo_code.strip().upper()

    if code == "ADG20":
        return round(subtotal * 0.80, 2)

    elif code == "WINTER500":
        return round(max(0, subtotal - 500), 2)

    return round(subtotal, 2)