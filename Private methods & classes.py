class Class ():

    __variable = "TS4386-06-H-015"

    def __private ():
        print ("This is a Private function.")

    def public (self):
        print ("My private variable is : ", Class.__variable)

pub = Class()

pub2 = pub.public()

prv = pub.__private()