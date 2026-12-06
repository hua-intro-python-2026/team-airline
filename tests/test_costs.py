import pytest
from app.costs import remaining_seats

def test_remaining_seats_edges():
    assert remaining_seats(0) == 160
    assert remaining_seats(160)== 0
    
    
def test_remaining_seats_normal():
    assert remaining_seats(50)==110

def test_remaining_seats_outside_borders():
    with pytest.raises(ValueError):
        remaining_seats(161)
    with pytest.raises(ValueError):
        remaining_seats(-1)