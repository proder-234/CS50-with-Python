from plates import is_valid

def test_is_valid():

    assert is_valid("AB123") == True

    assert is_valid("XY987") == True

    assert is_valid("A1B2C3") == False

    assert is_valid("AA12") == True

    assert is_valid("AB") == True

    assert is_valid("XYZ123") == True

    assert is_valid("K8L9") == False

    assert is_valid("M1234") == False
