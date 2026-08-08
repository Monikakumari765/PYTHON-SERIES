# recursion =a function that calls itself in order to solve a problem
# two cases = base case = the condition given to stop the recursion function   and recursive case  = it is the condition where function calling itself.
def factorial(n):
    if n==1:
        return 1
    return n*factorial(n-1)

print (factorial(6))
 