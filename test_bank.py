from bank import value

def test_value():
    result = value("hello")
    assert result == 0, f"Expected 0 for 'hello', but got {result}"

def test_value_contains_hello():
    result = value("hey there, hello!")
    assert result == 0, f"Expected 0 for greeting containing 'hello', but got {result}"

def test_value_starts_with_h():
    result = value("hi")
    assert result == 20, f"Expected 20 for greeting starting with 'h', but got {result}"

def test_value_no_h_or_hello():
    result = value("good morning")
    assert result == 100, f"Expected 100 for greeting without 'h' or 'hello', but got {result}"

def test_value_with_extra_spaces():
    result = value("  hello ")
    assert result == 0, f"Expected 0 for 'hello' with extra spaces, but got {result}"

def test_value_lowercase_h():
    result = value("hmm")
    assert result == 20, f"Expected 20 for greeting starting with 'h', but got {result}"

def test_value_empty_string():
    result = value("")
    assert result == 100, f"Expected 100 for an empty greeting, but got {result}"


