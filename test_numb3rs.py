import pytest
from numb3rs import validate  # Assuming validate function is in numb3rs.py

def test_valid_ips():
    assert validate("192.168.0.1") == True
    assert validate("0.0.0.0") == True
    assert validate("127.0.0.1") == True
    assert validate("192.168.01.1") == False
    assert validate("192.168.1.01") == False
    assert validate("300.200.100.50") == False
    assert validate("123.45.678") == False
    assert validate("a.b.c.d") == False
    assert validate("192.168.-1.1") == False
    assert validate(".192.168.1.1") == False
    assert validate(None) == False
    assert validate("") == False
    assert validate(123) == False
    assert validate(["192", "168", "0", "1"]) == False
    assert validate({}) == False
    assert validate("192.168.0.1.1") == False
    assert validate("0.0.0.0") == True
    assert validate("255.255.255.255") == True
    assert validate("1.0.0.0") == True
    assert validate("0.0.0.256") == False
    assert validate("192.168.0.-1") == False
    assert validate(".192.168.0.1") == False

if __name__ == "__main__":
    pytest.main()
