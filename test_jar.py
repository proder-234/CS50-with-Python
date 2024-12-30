from jar import Jar

def test_init():
    jar = Jar()
    assert jar.size == 0
    assert jar.capacity == 12

def test_str():
    jar = Jar()
    assert str(jar) == ""

    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

def test_deposit():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"

    try:
        jar.deposit(1)
    except ValueError as e:
        assert str(e) == "Cannot deposit more than 12 cookies"

def test_withdraw():
    jar = Jar()

    try:
        jar.withdraw(1)
    except ValueError as e:
        assert str(e) == "Not enough cookies to withdraw"

    jar.deposit(5)
    assert str(jar) == "🍪🍪🍪🍪🍪"
    jar.withdraw(2)
    assert str(jar) == "🍪🍪🍪"

    try:
        jar.withdraw(4)
    except ValueError as e:
        assert str(e) == "Not enough cookies to withdraw"

    jar.withdraw(3)
    assert str(jar) == ""  

