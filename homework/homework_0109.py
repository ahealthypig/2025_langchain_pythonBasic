# 아래는 문제만 5개입니다. (입문자용, 클래스 기초 + 생성자 + 메서드 작성 수준)


# 1) BankAccount (계좌 클래스)
#    •   클래스명: BankAccount
#    •   속성: owner(예금주), balance(잔액)
#    •   생성자: owner, balance(기본값 0)
#    •   메서드
#    •   deposit(amount) : 잔액에 입금
#    •   withdraw(amount) : 잔액에서 출금 (잔액 부족이면 출금하지 않기)
#    •   info() : "홍길동님의 잔액: 10000원" 형태 문자열 반환

class BankAccount :
    owner = ""
    balance = 0

    def __init__(self, owner = "", balance = 0) :
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount) :
        if amount > self.balance :
            self.balance += amount
        else : 
            print(f"잔액이 {self.balance}원 입니다.")
    
    def withdraw(self, amount) :
        if amount < self.balance :
            self.balance -= amount
        else :
            print("잔액이 부족합니다. 출금 불가능!")
    
    def info(self) :
        return f"{self.owner}님의 잔액 : {self.balance}원"


whatMoney = BankAccount(owner="태수경", balance=500)
whatMoney.deposit(0)
whatMoney.withdraw(1000)

print(whatMoney.info())


print("")
# 2) Student (학생 성적 클래스)
#    •   클래스명: Student
#    •   속성: name, scores(정수 리스트)
#    •   생성자: name, scores
#    •   메서드
#    •   total() : 총점 반환
#    •   average() : 평균 반환
#    •   is_pass() : 평균이 60 이상이면 True, 아니면 False


class Student :
    name = []
    scores = []

    def __init__(self, name, scores) :
        self.name = name
        self.scores = scores

    def total(self) :
        total_score = 0
        for score in self.scores :
            total_score += score   
        return total_score
    
    def average(self) :
        return self.total() / len(self.scores)
    
    def is_pass(self) :
        return self.average() >= 60
            

student = Student("태수경", [70, 80, 90])

print("총점 :", student.total())
print("평균 :", student.average())
print("합격 여부 :", student.is_pass())


print("")
# 3) Rectangle (사각형 클래스)
#    •   클래스명: Rectangle
#    •   속성: width, height
#    •   생성자: width, height
#    •   메서드
#    •   area() : 넓이 반환
#    •   perimeter() : 둘레 반환
#    •   is_square() : 정사각형이면 True, 아니면 False

class Rectangle :
    width = 0
    height = 0

    def __init__(self, width, height) :
        self.width = width
        self.height = height
    
    def area(self) :
        return self.width * self.height
    
    def perimeter(self) :
        return (self.width + self.height) * 2
    
    def is_square(self) :
        return self.width == self.height

rect = Rectangle(50, 50)

print("면적(㎡) :", rect.area())
print("둘레(mm) :", rect.perimeter())
print("정사각형인가요? :", rect.is_square())


print("")
# 4) Car (자동차 클래스)
#    •   클래스명: Car
#    •   속성: model(모델명), fuel(연료량)
#    •   생성자: model, fuel(기본값 0)
#    •   메서드
#    •   refuel(amount) : 연료량 증가
#    •   drive(distance) : distance만큼 주행 시도
#    •   규칙: 1km 주행에 연료 1 소모
#    •   연료가 부족하면 주행하지 않기
#    •   status() : 현재 모델명과 연료량을 문자열로 반환

class Car :
    model = ""
    fuel = 0

    def __init__(self, model, fuel) :
        self.model = model
        self.fuel = fuel

    def refuel(self, amount) :
        if amount > 0 :
            self.fuel += amount
    
    def drive(self, distance) :
        if self.fuel >= distance :
            self.fuel -= distance
            print(f"{distance}km 주행했습니다.")
        else :
            print("연료가 부족해서 주행이 불가능합니다.")

    def status(self) : 
        return f"모델명 : {self.model}, 연료량 : {self.fuel}"


carName = Car("벤츠", 10)

carName.drive(10)
carName.refuel(7)
print(carName.status())


print("")
# 5) TodoList (할 일 목록 클래스)
#    •   클래스명: TodoList
#    •   속성: owner, todos(문자열 리스트)
#    •   생성자: owner (todos는 빈 리스트로 시작)
#    •   메서드
#    •   add(task) : 할 일 추가
#    •   remove(task) : 할 일 삭제 (없으면 삭제하지 않기)
#    •   show() : 할 일 목록을 보기 좋게 문자열로 반환 (예: 번호 붙여 출력)

class TodoList :
    def __init__(self, owner) :
        self.owner = owner
        self.todos = []

    def add(self, task) : 
        self.todos.append(task)
    
    def remove(self,task) :
        if task in self.todos :
            self.todos.remove(task)
    
    def show(self):
        text = self.owner + "의 할 일 목록\n"

        for i in range(len(self.todos)):
            text += str(i + 1) + ". " + self.todos[i] + "\n"

        return text


todo = TodoList("수경")

todo.add("운동")
todo.add("공부")
todo.add("장보기")

print(todo.show())

todo.remove("공부")
print(todo.show())








