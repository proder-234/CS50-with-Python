from twttr import shorten

def test_shorten_basic_lowercase_vowels():
    result = shorten("hello")
    assert result == "hll", f"Expected 'hll', but got {result}"

def test_shorten_uppercase_vowels():
    result = shorten("HELLO")
    assert result == "HLL", f"Expected 'HLL', but got {result}"

def test_shorten_no_vowels():
    result = shorten("rhythm")
    assert result == "rhythm", f"Expected 'rhythm', but got {result}"

def test_shorten_mixed_case():
    result = shorten("HeLLo WoRLd")
    assert result == "HLL WRLd", f"Expected 'HLL WRLd', but got {result}"

def test_shorten_empty_string():
    result = shorten("")
    assert result == "", f"Expected an empty string, but got {result}"

def test_shorten_special_characters():
    result = shorten("!@#$%^&*()")
    assert result == "!@#$%^&*()", f"Expected '!@#$%^&*()', but got {result}"

def test_shorten_with_digits():
    result = shorten("hello123")
    assert result == "hll123", f"Expected 'hll123', but got {result}"

def test_shorten_only_vowels():
    result = shorten("aeiou")
    assert result == "", f"Expected an empty string, but got {result}"




