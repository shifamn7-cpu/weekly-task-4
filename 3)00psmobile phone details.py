#3)MOBILE PHONE DETAILS
class Mobile:
    def __init__(self,brand,model,price):
        self.brand=brand
        self.model=model
        self.price=price
    def apply_discount(self,discount_amount):
        if discount_amount>0 and discount_amount<=self.price:
            self.price-=discount_amount
            print("Discount applied successfully")
        else:
            print("Enter a positive Number")
    def display_mobile(self):
        print("--Mobile Details--")
        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Price:",self.price)
p1=Mobile("iphone","17 pro",250000)
p1.apply_discount(5000)
p1.display_mobile() 
        
    