class Rect:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def calculate_area(self):
        return self.length*self.width
    def calculate_perimetere(self):
        return (self.length*self.width)*2

l=int(input("Enter length of the rectangle: "))
b=int(input("Enter width of the rectangle: "))
u=(input("Enter unit : "))
obj=Rect(l,b)
result=obj.calculate_area()
print("Area of rectangle: ",result,u)
result2=obj.calculate_perimetere()
print("Perimetere of rectangle: ",result2,"sq.",u)