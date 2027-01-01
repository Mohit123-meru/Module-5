from abc import ABC
class Plants (ABC):

    def Movement ():
        pass

class Humans (Plants):
    
    def Movement ():
        print ("Us Humans can walk and climb.")

class Animals (Plants):
    
    def Movement():
        print ("Us Animals can run from birth and pounce on you.")

class Robots (Plants):

    def Movement ():
        print ("Us Robots can glide and hover just over the ground")

class Birds (Plants):

    def Movement():
        print ("Us Birds can soar in the sky and Dive-bomb you.")

Humans.Movement()
Animals.Movement()
Robots.Movement()
Birds.Movement()