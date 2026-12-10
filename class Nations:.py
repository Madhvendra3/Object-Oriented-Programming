class India():
    def capital(self):
        print("New Delhi")
    def language(self):
        print("Hindi, punjabi, malayalam etc.")    
    def country(self):
        print("developing")
class USA():
    def capital(self):
        print("Washington DC")
    def language(self):
        print("English (american)")    
    def country(self):
        print("developed")
obj_Ind =  India()
obj_USA = USA() 

for country in (obj_Ind,obj_USA):
    country.capital
    country.language
    country.country
    

                       