from classEx2 import Snack
import json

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
    print(s.to_dic())

print(mySnack.to_json())        # mySnack 객체를 json으로 표현
print(mySnack2.to_json())       # mySnack2 객체를 json으로 표현

# mySnack, mySnack2를 리스트로 묶어서 모든 과자 객체를 하나의 json으로 표현
print(json.dumps(
   [s.to_dic() for s in snacks],
   ensure_ascii=True,
))