#STEP 1ST: Create and open file
#Creating a file and writing initial student data
'''
file=open("students_details.txt","w")
file.write("101, Adil, 90\n")
file.write("102, Ramu, 85\n")
file.write("103, Jyotish, 92\n")
file.close()

#STEP 2: Search Student

search_id="102"
found=False
file=open("students_details.txt","r")
for line in file:
    data=line.strip().split(",") 
    

    # strip = unwanted space ko delete karne ke liye use hota hai.
    # split = string ko list me convert karne ke liye use hota hai.
    
    
    if data[0]==search_id:
        print("Student Found:",line)
        found=True
file.close()

#Step 3: Delete Operation
delete_id = "101"
file=open("students_details.txt","r")
lines=file.readlines()
file.close()

file=open("students_details.txt","w")
for line in lines:
    data=line.strip().split(",")
    if data[0]!=delete_id:
        file.write(line)
file.close()
'''
#step 4: 

# update_id="103"
# new_data="103, shivam, 96\n"

# file=open("students_details.txt","r")
# lines=file.readlines()
# file.close()
# file=open("students_details.txt" ,"w")
# for line in lines:
#     data=line.strip().split(" ,")
#     if data[0]==update_id:
#         file.write(new_data)
#     else:
#         file.write(line)
# file.close()
# print("Student Details Updated Successfully")


#read file line by line                
# file=  open("students_details.txt","r") 
# print("\n Reading file line by line ")  
# for line in file:
#     print (line.strip())
# file.close()   


#remove lines containing 'n'
input_file=open("students_details.txt" ,"r")
output_file=open("filtered.txt" , "w")
for line in input_file:
    if 'n' not in line:
        output_file.write(line)
input_file.close()
output_file.close()
print("\n Filtered File created (no 'n' lines)")   
print("---------------")     
file=open("Filtered.txt","r")
print("\n Reading file line by line ")
for line in file:
    print (line.strip())
file.close()    



