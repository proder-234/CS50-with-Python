import pytest
from numb3rs import validate

def test_valid_ips():
    assert validate("1.2.3.4") == True
    assert validate("1.2.3") == False
    assert validate("1.2") == False
    assert validate("1") == False
    assert validate("cat") == False
    assert validate("255.255.255.255") == True
    assert validate("512.1.1.1") == False
    assert validate("1.512.1.1") == False
    assert validate("1.1.512.1") == False
    assert validate("1.1.1.512") == False

if __name__ == "__main__":
    main()
