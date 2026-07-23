#errors and eceptions
x=5
if x<0:
    raise Exception("x should be positive")
assert(x>=0),"x is not positive"

try:
    a=5/0
except Exception as e:
    print(e)
    print("Error occured")
except ZeroDivisionError as e:
    print(e)
    print("ZeroDivisionError occured")
except TypeError as e:
    print(e)
    print("TypeError occured")
else:
    print("No error occured")
finally:
    print("Cleaning up resources")

class ValueTooLowError(Exception):
    pass
class ValueTooHighError(Exception):
    def __init__(self, message, value):
        self.message = message
        self.value = value
def test_value(x):
    if x<5:
        raise ValueTooLowError("Value is too low")
    if x>10:
        raise ValueTooHighError("Value is too high", x)

try:
    test_value(11)
except ValueTooLowError as e:
    print(e)
except ValueTooHighError as e:
    print(e.message, e.value)
finally:
    print("Cleaning up resources")
    