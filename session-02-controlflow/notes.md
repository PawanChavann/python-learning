if statement: 
syntax -> if condition:
                (indentation) task to perform if condition is true.
          elif condition:
                else if to check some other condition if the 1st one is false.
          else:
                when all the conditions are false perform this task.
you can check for multiple conditions as well by using and/or words between 2 conditions.
you can use comparison operators within the conditions. eg if 2 >= 1:

**Dictionaries
stores data in form of key value pairs
syntax; personal_details = {
    "name":"pawan",
    "age":21,
    "city":"pune"
}

**While loop
Syntax: while condition:
            task
runs until the condition is true.

**For loop:
syntax: for variable in range()/directly some data structure:
            task
eg for friend in friends:
        print(friend)

for i in range(2,10):    from 2 to 10 not including 10
    print(i)


**Nested loops:
lets understand using 2D list
2D list-> grid = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

lists inside list
to access each element of this grid we use nested loops
for row in grid:
    for col in row:
        print(col) -> this will access all the elements and print them one by one

