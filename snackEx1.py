from classEx2 import Snack

nutrition = {"나트륨" : "200mg", "탄수화물" : "18g"}
mySnack = Snack(productName="새우깡",
                wight=100.5,
                price=1500,
                nutrition=nutrition)
mySnack.displayInfo()

mySnack2 = Snack(productName="감자깡", wight=500.5, price=3500, nutrition=nutrition)
mySnack2.displayInfo()


snacks = []
snacks.append(mySnack)
snacks.append(mySnack2)

for s in snacks : 
    s.displayInfo()