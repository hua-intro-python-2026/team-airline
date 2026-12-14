def fullest_flight(flights):

    """Return the highest booking flight. On a tie, the first. None if empty."""
    
    max_flight_name = " "
    max_percentage = -1

    for f in flights:
        percentage = (f["booked"] / f["seats"]) * 100
        if percentage > max_percentage:
            max_percentage = percentage
            max_flight_name = f["flight"]

    if max_flight_name == " ":
        return None
    
    return max_flight_name
