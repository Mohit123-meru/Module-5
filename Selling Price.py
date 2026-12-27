class Selling_price () :

    def __init__(self):
        self.__selling = 1200
        
    def Current_price (self) :
        print ("The selling price is : ", self.__selling)

    def New_price (self, n_price) :
        self.__selling = n_price

New_p = Selling_price()

New_p.Current_price()

New_p.__selling = 1500

New_p.Current_price()
New_p.New_price(1500)
New_p.Current_price()