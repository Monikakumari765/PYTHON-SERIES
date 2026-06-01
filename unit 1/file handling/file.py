# file handling is used to store ,modify and store data  and data transferin a efficient way modes the file handling 
# r="read" 
# w="write" 
# a="append" 
# Create a file and write data into it
# file = open("student.txt", "w")
# file.write("Name: Monika\n")
# file.write("Course: BTech\n")
# file.close()


# write mode has two purposes = 1. if the file  exist remove the old content of file and write the current content . 
# 2. if the file does not exist it will creates a new file then write the current cintent .

# print("File created and data written successfully")

# # Read file data
# file = open("student.txt", "r")
# data = file.read()
# print(data)
# file.close()

# Append data (add new data without deleting old data)
# file = open("student.txt", "a")
# file.write("City: Indore\n")
# file.close()

# # Read whole content including appended data
# file = open("student.txt", "r")
# for line in file:
# print(line.strip())  # remove extra newline
# file.close()           

#upadate specific content
file=open("student.txt","r")
data=file.read()
file.close()

data=data.replace("Monika","jasika")
file=open("student.txt","w")
file.write(data)
file.close()
print("File updated successfully")

file=open("student.txt","r")
updated_data=file.read()
print(updated_data)
file.close()

# delete content inside file

with open ("student .txt","w") as file:
     file.write(" ")
print("File cleared successfully!")

file=open("student .txt","r")
data=file.read()
print(data)
file.close()
# with me file.close nhi likhna hota h kyuki with block ke end me file automatically close ho jata h
# CRUD operations - create, read, update, delete