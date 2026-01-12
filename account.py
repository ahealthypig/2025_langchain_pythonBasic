class Account : 
    # 필드...
    def __init__(self, owner, balance) :
        self.owner = owner      # owner는 public
        self.__balance = balance        # balance라는 멤버 변수 private하게 생성 됨
    
    def getBalance(self) : 
        return self.__balance
    
    def deposit(self, money) : 
        self.__balance += money
    
    def withDraw(self, money) :
        if self.__balance < money : 
            print("잔액이 부족합니다.")
            return
        else : 
            self.__balance -= money


acc1 = Account("Tom", 1000)
print(acc1.owner)
# print(acc1.__balance)     # __balance는 private하므로, 변수명으로 접근하지 못함.
# 아래처럼 getter 함수를 통해서만 접근 가능하다.
print("잔액 : " , acc1.getBalance())
acc1.deposit(500) 
print("잔액 : " , acc1.getBalance())
acc1.withDraw(800)
print("잔액 : ", acc1.getBalance())
