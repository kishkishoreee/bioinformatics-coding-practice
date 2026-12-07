#for multiple line strings to print or store into a variable use the triple quotes ''' or """
print(''' hello im kishore
studying msc integrated bioinformatics 

im interested to learn python
which is used to learn ai ml in future''')
course="python for beginners"
print(course[0])#[] is used to get a character by specifying its index,index number always start from zero
print(course[1])
print(course[-1])#negative index number is start from the last character of the string
print(course[0:3])#semi colon is used to get the desired number of characters by using with the index number 
#the above print function give the output as first 3 character of the string 
print(course[:5])#if we do not give the start index number it automatically take it 0 as the start index
print(course[2:15])
#for copy or clone a string into a another variable we use only semi colon because it automatically take start index as 0 and end index as the whole length of the string
new_course=course[:]
print(new_course)



