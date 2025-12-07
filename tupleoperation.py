tuplex=("Tuple",False,3.2,1)
print(tuplex)
# Print a tuple
tuplex=(4,6,2,8,3,1)
print(tuplex)
#Tuple is immutable. You can not add new element
#Using mearge of the tuple with the + operator. You can add an element and it will create new element
tuplex=tuplex+(9,)
print(tuplex)
# count the number of occurrences of item 50 from a tuple 
tuple1=(50,10,60,70,50)
print(tuple1.count(50))
tuplex=(2,4,3,5,4,6,7,8,6,1)
#Used tuple [Start : Stop] the start index is exclusive and the stop index is
_slice=tuplex[3:5]
#Is exclusive
print(_slice)
#If the start index isin't defined,taken from the begning of the tuple
_slice=tuplex[:6]
print(_slice)