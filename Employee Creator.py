class Employee:

    def __init__(self):
        print ("Employee Created.")

    def __del__(self):
       print ("Employee deleted.") 

def obj_create ():
    employee = Employee()
    print ("The funtion has ended.")
    return (employee)

print ("Iniitializing the Program.")
obj_create()