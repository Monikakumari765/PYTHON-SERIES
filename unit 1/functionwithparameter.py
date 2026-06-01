#function with parameter without return
def function_name(parameter1,parameter2):
    print("hello",parameter1,"your id",parameter2)

    
function_name("monika",19)
#function with parameter without return
def add(parameter1,parameter2):
    print("1st Number:",parameter1,"2nd Number:",parameter2)
    return parameter1+parameter2
    
print (add(1,1))

add(1,1)
#using value returned by function
print("**********")
c=add(3,2)
print (c)
#lambda is a keyword special 
#Advanced Function
#lambda arguments :expression
add=lambda a,b:a+b
print(add(4,5))


square=lambda a:a*a
print(square(4))


