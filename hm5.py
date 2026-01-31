#store following word meanings in a python dictionary
# table : "a piece of furniture", "list of facts & figures"     cat : "a small animal"

dic = {
    "table" : ("a piece of furniture","list of facts & figures"),
    "cat" : "a small animal"
}
print(dic)

#you are given a list of subjects for students. assume one classroom is required for 1 subject. how many classrooms are needed by all students.
subjects = {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}
total = len(subjects)
print("Total subjects are : ",total, "\n Total Subjects = Total required classrooms : ", total)

#WAP to enter marks of 3 subjects from the user and store them in a dictionary. start with an empty dictionary and add one by one. use subject name as key and marks as values.
student = {}
phy = input("Enter Marks for PHYSICS : ")
chem = input("Enter Marks for CHEMISTRY : ")
bio = input("Enter Marks for BIOLOGY : ")
student["PHYSICS"] = phy
student["CHEMISTRY"] = chem
student["BIOLOGY"] = bio

print(student)

#figure out a way to store 9 and 9.0 as seperate values in the set.
set3 = {9,'9.0'}
print(set3)