# routes.py

# Distance between cities in kilometres.
# Routes are stored once; travel is allowed both ways.

ROUTES = {
    ("New Delhi", "Mumbai"): 1460,
    ("New Delhi", "Kolkata"): 1525,
    ("New Delhi", "Chennai"): 2200,
    ("New Delhi", "Hyderabad"): 1670,
    ("Mumbai", "Kolkata"): 1970,
    ("Mumbai", "Chennai"): 1300,
    ("Mumbai", "Hyderabad"): 711,
    ("Kolkata", "Chennai"): 1200,
    ("Kolkata", "Hyderabad"): 1600,
    ("Chennai", "Hyderabad"): 633
}


def get_cities():
    """Return a sorted list of all available cities."""
    cities = set()

    for route in ROUTES:
        cities.add(route[0])
        cities.add(route[1])

    return sorted(cities)


def get_distance(source, destination):
    """Find the distance between two cities, in either direction."""

    if source == destination:
        return 0

    if (source, destination) in ROUTES:
        return ROUTES[(source, destination)]

    if (destination, source) in ROUTES:
        return ROUTES[(destination, source)]

    return None