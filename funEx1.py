# 사용자 정의 함수 연습(함수 만들기, 호출 연습)

# def sayHello(userName, age) :
#     print(f"{userName}님 Hello!", age)
#     age = age + 1
#     return age

# userName = input("이름을 입력하세요 : ")
# age = 20
# age = sayHello(userName, age)
# print(age)


# ---------------------------------------------------
print("")
# ------------------ 혼자 연습한 것 ------------------
def say_hello(name, age):
    print(f"{name}({age})님, 안녕하세요!")

name = input("이름을 입력하세요 >> ")
age = input("나이를 입력하세요 >> ")
say_hello(name, age)
# ---------------------------------------------------


print("")
'''

# 두 개의 정수를 입력받아 각각 덧셈, 뺄셈, 나눗셈, 곱셈을 하는 함수로 결과를 만들어 출력

'''

def myAdd(a, b) : 
    return a + b

# def mySub(a, b) : 
#     return a - b
def mySub(a, b) : 
    if a < b :
        return b - a
    else :
        return a - b

def myDiv(a, b) : 
    return a / b

def myMul(a, b) : 
    return a * b

def myOperator(a, b, oper) : 
    result = 0 ;
    if oper == '+' : 
        result = myAdd(a, b)
    elif oper == '-' : 
        result == mySub(a, b)
    elif oper == '*' : 
        result == myMul(a, b)
    


a = int(input("a 입력 : "))
b = int(input("b 입력 : "))
oper = inpu("연산자 입력 >> ")

print(myAdd(a, b))
print(mySub(a, b))
print(myDiv(a, b))
print(myMul(a, b))

print(myOperator)

# 연습문제 ) a를 b번 곱하는 함수를 만들어라

def nMul(a, b) : 
    return a ** b

def nMul2(a, b) : 
    result = 1
    for i in range(b) :
        result *= a
    return result

print(nMul(a, b))
print(nMul2(a, b))

W
def mySum(list) : 
    print(list)
    list[0] = 10
    return list


List = [1,2,3,4,10]
print(mySum(list))