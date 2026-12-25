Name = input ("What is your name? : ")
Age = input ("What is your age? : ")
Height = input ("What is your Height (in cm)? : ")
Eye_colour = input ("What is your eye colour? : ")
Fav = input ("What os your Favourite sport? : ")


class Family_Member:
    def __init__(self, Height, Eye_colour):
        self.Height = Height
        self.Eye_colour = Eye_colour

    def ph_features(self):
        print ("Height is : ", self.Height)
        print ("Eye colour is : ", self.Eye_colour)

class New_Member (Family_Member) :
    def __init__(self, Name, Age, Height, Eye_colour):
        super().__init__(Height, Eye_colour)
        self.Name = Name
        self.Age = Age

    def ph_features(self):
        print ("The New member's name is : ", self.Name)
        print ("The New member's age is : ", self.Age)
        super().ph_features()

    def Fav_Sport(self, Fav) :
        self.Fav = Fav
        print (self.Name, end = "'s favourite sport is : ")
        print (self.Fav)

Info_Nmember = New_Member (Name, Age, Height, Eye_colour)
Info_Nmember.Fav_Sport(Fav)
Info_Nmember.ph_features ()