from greet import farewell, greet


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_greet_empty_name():
    assert greet("") == "Hello, !"


def test_farewell_basic():
    assert farewell("World") == "Goodbye, World!"
