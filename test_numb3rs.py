import pytest
from numb3rs import validate

def test_valid_ips():
    assert validate(r'192.168.0.1') == True
    assert validate(r'0.0.0.0') == True
    assert validate(r'127.0.0.1') == True
    assert validate(r"192.168.01.1") == False
    assert validate(r"192.168.1.01") == False
    assert validate(r"300.200.100.50") == False
    assert validate(r"123.45.678") == False
    assert validate(r"a.b.c.d") == False
    assert validate(r"192.168.-1.1") == False
    assert validate(r".192.168.1.1") == False
    

if __name__ == "__main__":
    pytest.main()
