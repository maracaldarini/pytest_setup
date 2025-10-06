from lib.greet import *

def test_greet_returns_hello_name():
    result = greet("Mara")
    assert result == "Hello, Mara!"