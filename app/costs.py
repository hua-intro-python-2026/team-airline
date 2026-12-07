total_seats = 160  # Assuming a fixed total number of seats
def remaining_seats(reserved_seats):
    """Return the number of remaining seats: the discrepancy between total capacity and reserved seats as total seats minus reserved seats. 0 Reserved --> 160 remaining. 160 reserved --> 0 remaining (flight is full). Negative or more than 160 reserved --> Value Error."""
    if reserved_seats < 0 or reserved_seats > total_seats:
        raise ValueError("There is a technical problem:seats must be between 0 and 160.")
    else:
        remaining_seats = total_seats - reserved_seats
        return remaining_seats
    