from app.rules import is_valid_bags
"""Tests def is_valid_bags from file rules.py"""
def test_is_valid_bags_border1():
    assert is_valid_bags(0) == True

def test_is_valid_bags_border2():
    assert is_valid_bags(2) == True

def test_is_valid_bags_negat():
    assert is_valid_bags(-3) == False

def test_is_valid_bags_normal():
    assert is_valid_bags(1) == True

def test_is_valid_bags_high():
    assert is_valid_bags(5) == False

def test_is_valid_bags_():
    assert is_valid_bags(-1) == False

def test_is_valid_bags():
    assert is_valid_bags(3) == False

