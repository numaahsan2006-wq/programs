#for i in range (0,5):
# A = "anything"
# print(ord('A'))
# print(chr(97))

# for i in range (0,2):
#     for j in range (0,5):
#         print((1), end=" ")
#     print()
# print(chr(94),chr(92),chr(93),chr(97))   

# n=5
# print("*"*n)

# n=5 #(prints in diff lines)
# for i in range(n):
#     print("*")

#to print in the same line
# n=5 
# for i in range(n):
#     print("*", end = " ")
    
#to print stars in square form
# n =4
# for i in range(0,4):
#     for j in range(0,4):
#         print("*", end = "  ")
#     print("")

#Increasing trinagle pattern
# for i in range(0,6): #rows
#     for j in range(i+1): #columns
#         print("N",end=" ")
#     print(" ")

#Decreasing triangle pattern
# for i in range(0,4):
#     for j in range(i,4):
#         print("*",end=" ")
#     print(" ")

#right sideed triangle (decreasing space and increasing stars)

# for i in range(0,5):
#     for j in range(i,5):
#         print(" ", end = " ")
#     for j in range(i+1):
#         print("*", end= " ")
        
#     print()
    
#Right sided triangle (increasing space and decreasing stars)
# for i in range(0,5):
#     for j in range(i+1):
#         print(' ',end=" " )
#     for j in range(i,5):
#         print("*",end=" ")
#     print(" ")
    
name = "NUMAAHSAN"

for i in range(len(name)):
    for j in range(i + 1):
        print(name[j], end=" ")
    print()