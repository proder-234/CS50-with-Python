import pytest
from numb3rs import validate

def test_valid_ips():
    assert validate("192.168.0.1") == True
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.0") == True
    assert validate("275.3.6.8") == False
    assert validate("0.0.0.0") == True
    assert validate("127.512.0.1") == True
    assert validate("100.200.300.50") == False
    assert validate("1.2.3.1000") == False
    assert validate("cat") == False
    assert validate("512.512.512.512") == False

if __name__ == "__main__":
    main()
