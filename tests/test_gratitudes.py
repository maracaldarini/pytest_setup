from lib.gratitudes import *

def test_initialises_empty_array():
    gratitude = Gratitudes()
    result = gratitude.gratitudes
    assert result == []

def test_initialises_unfinished_string():
    gratitude = Gratitudes()
    result = gratitude.format()
    assert result == "Be grateful for: "

def test_adds_and_formats_single_string():
    gratitude = Gratitudes()
    gratitude.add("friendship")
    result = gratitude.format()
    assert result == "Be grateful for: friendship"

def test_adds_and_formats_multiple_strings():
    gratitude = Gratitudes()
    gratitude.add("friendship")
    gratitude.add("family")
    result = gratitude.format()
    assert result == "Be grateful for: friendship, family"    

