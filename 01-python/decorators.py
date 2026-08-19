
import functools
''' a decorator is a function that takes another function as an argument
 and extends its behavious without explicitly modifying it .'''
def start_end_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print('start')
        result = func(*args ,**kwargs)
        print('end')
        return result
    return wrapper
@start_end_decorator
def greet():
    print('hello')

greet()
greet = start_end_decorator(greet)
greet()

@start_end_decorator
def add5(x):
    return x + 5

print(add5(5))
print(help(add5))
print(add5.__name__)  # wrapper