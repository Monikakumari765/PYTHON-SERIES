# exceptional handling in python 
# it is used to handle , manage error in own code so that main program does not crash
# try wrap risky code 
# except :handle error
# else: run if no error
# finally: always run code
# application : in databse connectivity , API fetching .

# ======================================================
#exceptional handling
# try:
#     x=int("abc")
# except:
#     print ("An Error Occurred")
# ======================================================

# try:
#     num=int(input("Enter a number"))
#     result=10/num
#     print("Result:",result)
# except ValueError:
#     print("Please enter a valid number ")
# except ZeroDivisionError:
#     print("Cannot divide by zero")

# =======================================================  

try:
    num=int(input("Enter a number"))
except ValueError:
    print("Please enter a number ")
else:
    print("Success correct it is a number :",num)
finally:
    print("Execution finished")

    

    
          
    

    