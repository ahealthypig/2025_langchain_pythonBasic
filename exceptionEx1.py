# while True : 
#     try : 
#         a = int(input("숫자 입력 >> "))
#         print(10 / a)
#     except ZeroDivisionError: 
#         print("0으로 나눌 수 없습니다!")
#     except ValueError : 
#         print("반드시 숫자만 입력하세요!")
#     else : 
#         print("숫자 입력 성공!")
#     finally : 
#         print("예외가 발생하든 안 하든 프로그램이 계속 진행 됩니다!")


age = int(input("나이 입력 : "))

if age < 20 :
    try : 
        raise ValueError("미성년자입니다!")
    except :
        print("미성년자는 출입할 수 없습니다!")
else : 
    print(age) 