# 9-2-26  DAY-20

#                                                                     FILE HANDLING

# WRITE(), "w"

'''a=open("Hani.txt","w")
a.write("CODEGNAN IT SOLUTIONS")
a.close()'''

'''a=open("Hani.txt","w")
a.write("PYTHON")
a.close()'''

# APPEND() "a"

'''a=open("Hani.txt","a")
a.write("Hani") # \t = tabspace, \n=newline
a.close()'''

# RUN-TIME CODE

'''a=open("Hani.txt","w") # using other variable
b=input("Enter the Data:")
a.write(b)
a.close()'''

#directly writing the data in runtime
'''a=open("Hani.txt","w")
a.write(input("data:"))
a.close()'''

# writing multiple lines in run-time
'''a=open("Hani.txt","w")
a.write(input("data:"))
a.close()'''

# READLINES(), read(),readline(),readlines()

#a=open("Hani.txt")
#print(a.read()) # it will display entire content
#print(a.readline()) # it will display first line
#print(a.read(9)) # it will display no.of characters
#print(a.readlines()) # it will display with \n in a list


# WRITELINES() ==> it makes every object side by side
'''a=open("Python.txt","w")
b=["MANJU","STEPHAN","BABLOO","HANI","CANDY"]
a.writelines(b) # it prints all elements side by side 
a.close()'''


'''a=open("Python.txt","w")
b=["MANJU","STEPHAN","BABLOO","HANI","CANDY"]
a.writelines("\n".join(b)) # it prints every element in a new line
a.close()'''


# without path reading

'''a=open("day2.py")
print(a.read())'''


# with path reading

#a=open("C:\Users\STEPHY HALLEL\Desktop\PYTHON\DAY-4,  OPERATORS.py") # unicode-error because \
'''a=open("C:\\Users\\STEPHY HALLEL\\Desktop\\PYTHON\\DAY-4,  OPERATORS.py") # no error because \\, squeez
print(a.read())'''


#                                                                     ERROR HANDLING

'''

1. SYNTAX - ERROR ==> COMPILE ERROR

2. RUN-TIME - ERROR ==> DURING EXECUTION TIME IT WILL HAPPENS

3. LOGICAL - ERROR ==> ERROR IN LOGIC(IT IS NOT VISISBLE)

'''

#1. SYNTAX - ERROR ==> COMPILE ERROR

'''for i in range(10):
    print(i,end=" ")''' #0 1 2 3 4 5 6 7 8 9 

'''for i in range(10)
print(i)''' # syntax error ==> SHOWS IN COMPILER ITSELF


#2. RUN-TIME - ERROR ==> DURING EXECUTION TIME IT WILL HAPPENS

'''a=int(input("a:"))
b=int(input("b:"))
print(a//b)'''# run-time error ==> SHOWS IN RUNTIME INTERPRETER


#3. LOGICAL - ERROR ==> ERROR IN LOGIC(IT IS NOT VISISBLE)

'''a=10
b=20
print(a-b)

a=15
b=30
if a>b:
    print("True")'''# logical error ==> NOT PRODUCE OUPUT (EMPTY OUTPUT)


#                                                                   EXCEPTION HANDLING




