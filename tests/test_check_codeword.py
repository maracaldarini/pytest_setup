from lib.check_codeword import *

def test_codeword_is_correct():
    result = check_codeword("horse")
    assert result == "Correct! Come in."

def test_codeword_with_correct_first_and_last_letter_only():
    result = check_codeword("house")
    assert result == "Close, but nope."

def test_codeword_with_wrong_word():
    result = check_codeword("helicopter")
    assert result == "WRONG!"

def test_codeword_with_correct_first_letter_and_wrong_last_letter():
    result = check_codeword("hunt")
    assert result == "WRONG!"

def test_codeword_with_wrong_first_letter_and_correct_last_letter():
    result = check_codeword("close")
    assert result == "WRONG!"
