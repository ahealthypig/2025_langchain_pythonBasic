# while 조건식 :
    # 반복 수행될 명령문(들)


# 숫자를 입력받아 1부터 그 숫자까지의 합을 구하는 프로그램을 작성.

num = int(input("숫자 입력 >> "))
i = 1
hap = 0
while i <= num :
    hap += i
    i += 1

print(hap)



dan = 1
i = 1
while dan <= 9 :
    i = 1
    while i <= 9 :
        print(f"{dan} * {i} = {dan * i}")
        i += 1
    print("")
    dan += 1


# 무한반복
while True : 
    print("ㅋ", end = " ")






















