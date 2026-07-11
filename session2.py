# list = [2,3,4,5,67,8]
# print(list)
# set = {2,3,4,5,67,8,8,8,8}
# print(set)
# dictionarystu = {'name': 'Numa', 'age': 19 , 'branch': 'CSE'}
# print(dictionarystu)
# tuple = (7,0,9,2,3,3,3,3)
# print(tuple[3])

# #to print a certain value in listl
# listl = [7,8,5,2,3,4]
# print(listl[2])
# listl.append(25)
# print('new list:',listl) 
# #this doesnt add at a certain index so we use insert
# listl.insert(6,90)
# print('inserted item:',listl)
# listl.sort()
# print(listl)

#TUPLE
# tuplet = (1,0,0,5,5,6,6,2,3,4,5)
# print(tuplet)
# # tuplet.insert(1,33) #tuples are immutable
# # print(tuplet)
# # tuplet.append(45)
# # print(tuplet) #you cant append a tuple
# # tuplet.sort() #cant sort tuple
# # print(tuplet)
# tuplet.count(2)
# print(tuplet)
# #to call a tuple by index
# print(tuplet[7])

#SET
sets = {0,1,2,3,4,5,20,40}
#print(sets)
sets.add('apple')
print(sets)
sets.remove(40)
print(sets)


#DICTIONARIES
dictd = {'name': 'Numa Ahsan', 'StudentID ': 160924729014, 'Branch': 'AIML'  }
#print(dictd)
#dictd.items()
print(dictd.items())
dictd.update({'name':16})
print(dictd)
