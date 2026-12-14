from app.stats import fullest_flight

"""Testing which is the fullest flight."""

def test_fullest_flight():
    flights = [
    {"flight": "A5 748", "to": "MAD", "seats": 180, "booked": 165},
    {"flight": "A5 356", "to": "BCN", "seats": 170, "booked": 130},
    {"flight": "A5 238", "to": "LYN", "seats": 200, "booked": 190},
    ]
    assert fullest_flight(flights) == "A5 238"

def test_fullest_flight_tie():
    flights = [
    {"flight": "A5 748", "to": "MAD", "seats": 200, "booked": 100},
    {"flight": "A5 998", "to": "ATH", "seats": 180, "booked": 90},
    ]
    assert fullest_flight(flights) == "A5 748"

def test_fullest_flight_empty():
    assert fullest_flight([]) == None

