from app.filters import flights_to
def test_two_flights_to_SCL():
    flights = [{"flight": "A1 251", "to": "LCA", "seats": 200, "booked": 200},
                {"flight": "A5 779", "to": "NRT", "seats": 180, "booked": 171},
                {"flight": "A2 385", "to": "JFK", "seats": 350, "booked": 210},
                {"flight": "A3 550", "to": "AKL", "seats": 100, "booked": 100},
                {"flight": "A4 873", "to": "ZNZ", "seats": 150, "booked": 85},
                {"flight": "A7 490", "to": "LIM", "seats": 130, "booked": 65},
                {"flight": "A7 615", "to": "WSI", "seats": 90, "booked": 0},
                {"flight": "A6 228", "to": "SCL", "seats": 210, "booked": 200},
                {"flight": "A6 377", "to": "SCL", "seats": 180, "booked": 77}]
    assert [f["flight"] for f in flights_to(flights, "SCL")] == ["A6 228", "A6 377"]

def test_flights_with_no_relevant_destination():
    assert flights_to([{"flight": "A1 251", "to": "LCA", "seats": 200, "booked": 200}], "ZRH") == []

def test_empty_list():
    assert flights_to([], "NRT") == []
    
def test_flights_with_destination_zero_reservations():
    flights = [{"flight": "A1 251", "to": "LCA", "seats": 200, "booked": 200},
                    {"flight": "A5 779", "to": "NRT", "seats": 180, "booked": 171},
                    {"flight": "A2 385", "to": "JFK", "seats": 350, "booked": 210},
                    {"flight": "A3 550", "to": "AKL", "seats": 100, "booked": 100},
                    {"flight": "A4 873", "to": "ZNZ", "seats": 150, "booked": 85},
                    {"flight": "A7 490", "to": "LIM", "seats": 130, "booked": 65},
                    {"flight": "A7 615", "to": "WSI", "seats": 90, "booked": 0},
                    {"flight": "A6 228", "to": "SCL", "seats": 210, "booked": 200},
                    {"flight": "A6 377", "to": "SCL", "seats": 180, "booked": 77}]
    assert [f["flight"] for f in flights_to(flights,"WSI")]== ["A7 615"]