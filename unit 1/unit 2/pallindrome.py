# pallindrome using recursion 
def pallindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return pallindrome(s[1:-1])
word = "hannah"
print(pallindrome(word))

# 1 and -1 is the first and last word remove from the word . 
# after that  function calling itself with the remaining word until the length of the word is less than or equal to 1.
#for not pallindrome word it will return false when the first and last word is not same.
file =open ("101,monika ,90\n")
file =open ("102,khushi,90\n")
file =open ("103,kriti ,90\n")

file.close()

#STEP 2 searching students

search_id = "102"
found = False

with open("Students_details.txt", "r") as file:
    for line in file:
        data = line.strip().split(",")
        
        if data[0] == search_id:
            print("student Found:", line)
            found = True
            break   # stop after finding

if not found:
    print("Student not found")
