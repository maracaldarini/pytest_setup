import pytest
from lib.present import *

def test_initialises_none():
    present = Present()
    assert present.contents == None

def test_adds_content_if_empty():
    present = Present()
    present.wrap("jumper")
    assert present.contents == "jumper"

def test_already_wrapped_error():
    present = Present()
    present.wrap("jumper")
    with pytest.raises(Exception) as e:
        present.wrap("watch")
    error_message = str(e.value)
    assert error_message == "A contents has already been wrapped."

def test_unwrap_if_not_empty():
    present = Present()
    present.wrap("jumper")
    assert present.unwrap() == "jumper"

def test_unwrap_error_if_contents_empty():
    present = Present()
    with pytest.raises(Exception) as e:
        present.unwrap()
    error_message = str(e.value)
    assert error_message == "No contents have been wrapped."