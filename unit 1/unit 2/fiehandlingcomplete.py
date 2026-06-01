#STEP 1ST: Create and open file
#Creating a file and writing initial student data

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