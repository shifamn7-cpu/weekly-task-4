#4)RECTANGLE AREA CALCULATOR
class Rectangle:
    def __init__(self,length,breath):
        self.length=length
        self.breath=breath
    def calculate_area(self):
        return self.length*self.breath
    def update_dimentions(self,new_length,new_breath):
        if new_length>0 and new_breath>0:
            self.length=new_length
            self.breath=new_breath
            print("Dimentions are updated!")
        else:
            print("Enter a Positive Value!")
p1=Rectangle(10,5)
print("Initial Area:",p1.calculate_area())
p1.update_dimentions(20,8)
print("updated Area:",p1.calculate_area())
      


        
    