from plates import is_valid

def test_is_valid():
    # Valid plates
    assert is_valid("AB123") == True  # Valid plate: Letters followed by numbers, no leading zero
    assert is_valid("XY987") == True  # Valid plate: Letters followed by numbers, two leading alphabets
    assert is_valid("AA12") == True  # Valid plate: Letters followed by numbers
    assert is_valid("AB") == True  # Valid plate: Just letters (length is 2)
    assert is_valid("XYZ123") == True  # Valid plate: Letters followed by numbers

    assert is_valid("A1B2C3") == False  # Invalid: Numbers appear in between letters
    assert is_valid("K8L9") == False  # Invalid: Numbers come before letters
    assert is_valid("AB0123") == False  # Invalid: Leading zero in the number
    assert is_valid("M1234") == False  #first are not letters
    assert is_valid("XY01") == False  # Invalid: Leading zero in the number
    assert is_valid("AB12XY") == False  # Invalid: Letters after numbers
    assert is_valid("A") == False  # Invalid: Length is too short
    assert is_valid("12345") == False  # Invalid: No alphabetic characters
    assert is_valid("AB#123") == False  # Invalid: Special character '#' is not alphanumeric
    assert is_valid("AB 123") == False  # Invalid: Space is not alphanumeric

