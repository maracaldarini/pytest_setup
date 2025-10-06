from lib.string_builder import *

def test_class_initalises_empty_string():
    string_builder = StringBuilder()
    result = string_builder.output()
    assert result == ""

def test_adds_single_string():
    string_builder = StringBuilder()
    string_builder.add("parmesan")
    result = string_builder.output()
    assert result == "parmesan"

def test_adds_multiple_strings_no_gap():
    string_builder = StringBuilder()
    string_builder.add("parmesan")
    string_builder.add("cheese")
    result = string_builder.output()
    assert result == "parmesancheese"

def test_returns_single_string_size():
    string_builder = StringBuilder()
    string_builder.add("parmesan")
    result = string_builder.size()
    assert result == 8 

def test_returns_concatenated_strings_size():
    string_builder = StringBuilder()
    string_builder.add("parmesan")
    string_builder.add("cheese")
    result = string_builder.size()
    assert result == 14

