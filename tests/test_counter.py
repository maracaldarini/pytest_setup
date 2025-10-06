from lib.counter import *

def test_counter_starts_at_zero():
    counter = Counter()
    result = counter.report()
    assert result == "Counted to 0 so far."


def test_adds_num_to_count_of_zero():
    counter = Counter()
    counter.add(5)
    result = counter.report()
    assert result == "Counted to 5 so far."

def test_adds_multiple_nums_to_count():
    counter = Counter()
    counter.add(5)
    counter.add(3)
    result = counter.report()
    assert result == "Counted to 8 so far."

def test_adds_negative_num_to_count():
    counter = Counter()
    counter.add(-3)
    result = counter.report()
    assert result == "Counted to -3 so far."
