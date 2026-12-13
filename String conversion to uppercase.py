class Alphabet:

    def __init__(self) :
        self.letter = ""

    def con_letter (self):
        self.letter = input ("Give a piece of string : ")

    def upper_con (self):
        print (self.letter.upper())

alphabet = Alphabet()
alphabet.con_letter()
alphabet.upper_con()


