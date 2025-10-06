from lib.report_length import *

def test_report_length_returns_seven_with_cabbage():
    result = report_length("cabbage")
    assert result == "This string was 7 characters long."

def test_report_length_returns__with_():
    result = report_length("how many letters in this string")
    assert result == "This string was 31 characters long."

