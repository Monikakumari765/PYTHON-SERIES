#advanced decorator
'''Decorator :a function that modifies other function without changinfg its original value'''
#creating Decorator Function
def my_decorator(func):
    def wrapper():
        print ("enter login details ")
        func()
        print ("successfully logined")
    return wrapper

#Main function with decorator
@my_decorator
def say_hello ():
    print("hello")

#calling main function with decorator
say_hello()
    
#advanced function:
def demo(*args, **kwargs):
    print("kwargs:",kwargs)

demo(1,2,3,4,5,6, name="monika",city="indore")    