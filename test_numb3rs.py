import pytest
from numb3rs import validate

def test_numbers():

    with pytest.raises(TypeError):
        validate("cat")

    assert validate("192.168.0.1") == True
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("127.0.0.1") == True
    assert validate("10.0.0.1") == True
    assert validate("256.256.256.256") == False
    assert validate("192.168.01.1") == False
    assert validate("192.168.1.01") == False
    assert validate("999.999.999.999") == False
    assert validate("300.200.100.50") == False
    assert validate("123.45.678") == False
    assert validate("a.b.c.d") == False



