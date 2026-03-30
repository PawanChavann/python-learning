Extension for python files -> .py
to run python program in terminal -> python3 filename.py

Print statement: Just write 'print()' & within the parenthis we write whatever we want to display on our console. 
eg print("hello world") 

Variables: syntax -> variable_name = value
note: in python always use '_' between to words while defining variable names
eg character_name = "Pawan"

Data Types: We have 3 basic datatypes: Strings, Numbers(whole number, decimal etc), Boolean(True or Fales). We dont have to specify the data type while creating a varible.
eg character_name = "Pawan" -> string
   character_age = 21 -> number 

To use a variable in the print statement: print("hello! welcome to python-learning " + character_name + " .")

Note: we can't concatinate int values with strings in print statement directly. Instead we use 
'f-string'. eg print(f"{name} is a {age} year old software engineer from pune")

*Strings
we directly print or store it in a variable and then print it. we can perform various operations on it by using functions such as upper(), lower(), isupper(), replace(), index() etc.
we use these functions by the help of dot operator '.' 
eg phrase = "Pawan Chavan"
   print(phrase.isupper)

note: Strings in python follow zero based indexing.

*Numbers
we can also use various functions to perform operations on numbers. round(), pow(), sqrt() etc.
There are more math functions that we can access by importing them: from math import *

Taking input from user: input("Enter the value")
we store the input from user in a variable.

While taking numbers as input python treats them as string by default. We have to typecast it into int or float based on our use. eg num = int(input("Enter the number))


**Lists (arrays)
syntax: var_name = ["values",....]
follows zero based indexing.
you can perform various operations on them using functions, such as sort(), reverse(), append(), .extend(), etc

**Tuples
syntax: var_name = (values)
tuples are immuteable. we cant change their values once created. 
the job it does is same as list.