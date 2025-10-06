import pytest
from lib.password_checker import *

def test_with_password_length_less_than_eight():
    password_checker = PasswordChecker()
    result = password_checker.check("margherita")
    assert result == True

def test_with_password_length_equal_eight():
    password_checker = PasswordChecker()
    result = password_checker.check("12345678")
    assert result == True

def test_with_password_less_than_eight():
    password_checker = PasswordChecker()
    with pytest.raises(Exception) as e:
        result = password_checker.check("12345")
    error_message = str(e.value)
    assert error_message == "Invalid password, must be 8+ characters."
    