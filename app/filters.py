def flights_to(flights, destination):
    """Return a new list with flights to destination, in the same order. [] if none."""
    result_flights= []
    for f in flights:
      if f["to"]== destination:
          result_flights.append(f)
    return result_flights 