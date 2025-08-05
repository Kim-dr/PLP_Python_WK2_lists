#create an empty list
my_list=[]

#append elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insert the value 15 at the second position on the list(index 1)
my_list.insert(1,15)

#extend my_list
my_list.extend([50,60,70])

#remove the last element from my list(index -1)
my_list.pop()

#sort my list in ascending order
my_list.sort()

#find and print the index value of 30 in my_list
index_30=my_list.index(30)
print("index of 30:",index_30)

#print final list
print("Final_my_list:",my_list)