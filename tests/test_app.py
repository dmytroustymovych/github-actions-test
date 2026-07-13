from myapp.app import add, subtract

def test_add():
    assert add(1, 2) == 3
    assert add(-3, -2) == -5

def test_subtract():
    assert subtract(3, 2) == 1
    assert subtract(-5, -2) == -3