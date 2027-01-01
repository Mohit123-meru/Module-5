class India ():

    def Capital (self):
        print ("India's Capital is New Delhi.")

    def Language (self):
        print ("India primarily speaks Hindi.")

    def Type (self):
        print ("India is a rising Star.")

class USA ():

    def Capital (self):
        print ("USA's capital is Washington DC.")

    def Language (self):
        print ("USA primarily speaks English.")

    def Type (self):
        print ("USA is a developed country.")

India_obj = India()

USA_obj = USA()

for i in (India_obj, USA_obj):
    i.Capital()
    i.Language()
    i.Type()