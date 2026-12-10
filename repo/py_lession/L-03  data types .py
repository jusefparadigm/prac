#data types
#str data type	(must be in " " or ' ') 
#01
call = "Hello  biologist"	
print (type (call))
#02
statement = "jusef is a pharmacist" 
print (type(statement))








#int data type (must be in whole numbers) 
dna_length = 20
print ( type(dna_length))










#float data type (must be in decimal numbers with a point ()) means fractional numbers and must be in decimal format for example: 20.5 which means the data type is float
#01
dna_conc = 20.5	
print (type (dna_conc))










#complex data type ( must use "j" to represent the imaginary part of the complex number) and must be in the form of a + bj where a is the real part and b is the imaginary part
#01
complex_num = 1j	
print (type (complex_num))	

#02
complex_num2 = 2 + 3j
print (type (complex_num2))	

#03
complex_num3 = 2 - 3j  
print (type (complex_num3))	

#04
#complex_num4 = 5i
#print (type (complex_num4))	#this will give an error because "i" is not a valid representation of the imaginary part of a complex number.









#list data type	(must be in [ ] brackets) means that the data is mutable and can be changed and means that the data is not fixed and can be modified
#01
name_list = ["dna", "rna", "protein"]	
print (type (name_list))







#tuple Data type ( must be in ( ) brackets)  tuple indicating that the data is immutable and cannot be changed and means that the data is fixed and cannot be modified
#01
name_tuple = ("dna", "rna", "protein")		
print (type (name_tuple))






#range Data type (must be in ( ) brackets) for example: range(6) which means the data type is range
#01
range_val = range(6)	
print (type (range_val))









#dict Data type	(must be in { } brackets) and must have (key : value pair)  
#01
dictionary_list= {"name" : "Jusef", "age" : 26}	
print (type (dictionary_list))






#set data type (must be in { } brackets) for example: {"dna", "rna", "protein"} which means the data type is set
#01
data_set = {"dna", "rna", "protein"}	
print (type (data_set))      







#frozenset Data type (must be in { } brackets) for example: frozenset({"dna", "rna", "protein"}) which means the data type is frozenset
#01
data_frozenset = frozenset({"dna", "rna", "protein"})		
print (type (data_frozenset))







#bool Data type (must be either True or False) for example: True or False  not true or false
#01
biology = True		
print (type (biology))

#02
a=1100
b=200
print(a>b)	#this will return True because 1100 is greater than 200
print (type(a>b))	#this will return <class 'bool'> because the result of the comparison is a boolean value.
print(a<b)
print(type(a<b))	#this will return False because 1100 is not less than 200)

#03
x=100
y=100
print(x==y)                     #print(x=y)   #it is not correctly written
print(type(x==y))






#bytes	Data type (must be in   b" "   format) for example: b"jusef" which means the data type is bytes
#01
data_bytes = b"jusef"	
print (type (data_bytes))







#bytearray Data type (must be in [ ] brackets) for the size of the bytearray example: bytearray(5)  which means the size of the bytearray is 5
#01
data_bytearray = bytearray(5)		
print (type (data_bytearray))





#memoryview Data type and  example: memoryview(bytes(5)) which means the size of the memoryview is 5
#01
data_memoryview = memoryview(bytes(5))		
print (type (data_memoryview))






#NoneType Data type (must be None) for example: None which means the data type is NoneType
#01
data_none = None	
print (type (data_none))
