class Fruits : 
  
    def __init__ (self, Colour, Price):
        self.Colour = Colour
        self.Price = Price

Fruit = Fruits("Red", "50/Kg")

print ("The colour of an Apple is : ", Fruit.Colour)
print ("The Price of an Apple is : ", Fruit.Price)
