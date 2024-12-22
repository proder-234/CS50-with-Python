import pytest
from bank import value  # Import the value function from bank.py

# Test case 1: Greeting contains 'hello'
def test_value_hello():
    result = value("hello")
    assert result == 0, f"Expected 0 for 'hello', but got {result}"

def test_value_hello_with_extra():
    result = value("   Hello there!  ")
    assert result == 0, f"Expected 0 for greeting containing 'hello', but got {result}"

def test_value_starts_with_h():
    result = value("hi")
    assert result == 20, f"Expected 20 for greeting starting with 'h', but got {result}"

def test_value_no_h():
    result = value("good morning")
    assert result == 100, f"Expected 100 for greeting starting with a letter other than 'h', but got {result}"

def test_value_with_spaces():
    result = value("   hello   ")
    assert result == 0, f"Expected 0 for 'hello' with spaces, but got {result}"

def test_value_uppercase_h():
    result = value("Hey there")
    assert result == 20, f"Expected 20 for greeting starting with 'H', but got {result}"

# Test case 7: Greeting without 'hello' or starting with 'h' (different starting letter)
def test_value_different_start():
    result = value("good day")
    assert result == 100, f"Expected 100 for greeting starting with a letter other than 'h', but got {result}"

# Test case 8: Empty greeting
def test_value_empty():
    result = value("")
    assert result == 100, f"Expected 100 for an empty greeting, but got {result}"

# Test case 9: Greeting with only 'h' in lowercase (edge case)
def test_value_single_h():
    result = value("h")
    assert result == 20, f"Expected 20 for 'h', but got {result}"
