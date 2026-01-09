# Snack(과자) 객체를 만든다.
# Snack은 productName, weight, price라는 속성을 가지고 있다.
# 생성자를 만들고, 생성자에서 상품명, 중량, 가격을 각각 초기화 할 수 있도록 만드세요.
# Snack은 displayInfo() 메서드를 가지고 있고, 
# displayInfo 메서드를 호출하면 상품명, 중량, 가격이 출력된다.

import json

class Snack : 
    productName = ""
    weight = 0.0
    price = 0
    cnt = 0     # 과자의 총 갯수(클래스 변수 : 모든 객체가 공유하는 변수)
    nutrition = {}

    # 생성자 역할 : 멤버 변수(필드)의 값을 초기화
    def __init__(self, productName="", wight=0.0, price=0, nutrition = {}) :        # 약식
        self.productName = productName
        self.weight = wight
        self.price = price
        self.nutrition = nutrition
        Snack.cnt += 1

# displayInfo() 메서드
    def displayInfo(self) : 
        print(f"상품명 : {self.productName}\n상품무게 : {self.weight}g\n상품가격 : {self.price}원\n과자갯수 : {Snack.cnt}개\n영양성분 : {self.nutrition}")

    def to_dic(self) :
        return {
            "productName" : self. productName,
            "weigh" : self.weight,
            "price" : self.price,
            "nutrition" : self.nutrition
        }
    
    def to_json(self, pretty=False) : 
        return json.dumps(
            self.to_dic(), 
            ensure_ascii=True,
            indent=2 if pretty else None
        )