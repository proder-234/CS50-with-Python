from seasons import seasons

def test_seasons():
    try:
        assert seasons("January 1 2000") == "Invalid date"  
    except ValueError as e:
        assert str(e) == "Invalid date"

    assert seasons("2023-12-30") == "Five hundred twenty-seven thousand forty minutes"
    assert seasons("2022-12-30") == "One million, fifty-two thousand, six hundred forty minutes"
    assert seasons("2022-12-29") == "One million, fifty-four thousand eighty minutes"
    assert seasons("1993-12-30") == "Sixteen million, three hundred five thousand, one hundred twenty minutes"

    try:
        assert seasons("2022-30-12") == "Invalid date"
    except ValueError as e:
        assert str(e) == "Invalid date"


