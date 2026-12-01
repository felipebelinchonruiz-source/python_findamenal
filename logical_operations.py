# logical operators: or and not 
#bool:true or false 
b1= True
b2 = False
print(f"the type and value of 'b1' is {int(b1)} and {int(b1)} respectively");
print(f"the type of variable of 'b2' is {int(b2)}")
condition1 = True
condition2 = True
condition3 = False
print(condition1 and condition2)
if condition1 and condition2:
    print("all conditions are satisfied")

    if condition1 and condition2 and condition3:
        print("all conditions are satisfied")


print ("practice 2")
print(condition1 or condition2)
print(condition1 or condition2 or condition3)
if condition1 or condition2 or condition3:
    print("one of the conditions is satisfied")