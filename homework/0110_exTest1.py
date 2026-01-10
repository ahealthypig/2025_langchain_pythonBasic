print("\npart.1")
# Part 1: 기초 연산 및 입출력
# 1. 자기소개: 이름과 나이를 변수에 저장하고 f-string을 사용하여 "제 이름은 OOO이고, 나이는 OO살입니다."라고 출력하세요.
name = "태수경"
age = 31
print(f"제 이름은 {name}이고, 나이는 만{age}살입니다.")
      
# 2. 사각형 넓이: 가로와 세로 길이를 사용자로부터 입력받아 넓이를 구하세요. (입력은 문자열로 들어오니 형변환 주의)
user_wide = int(input("가로 길이를 입력하세요 : "))
user_hight = int(input("세로 길이를 입력하세요 : "))
extent = user_wide * user_hight
print(f"가로(mm) : {user_wide}, 세로(mm) : {user_hight}, 넓이(㎡) : {extent}")

# 3. 나머지와 몫: 두 숫자를 입력받아 몫(//)과 나머지(%)를 각각 출력하세요.
user_num1 = int(input("숫자1을 입력하세요 : "))
user_num2 = int(input("숫자2를 입력하세요 : "))
print(f"몫 : {user_num1 // user_num2}, 나머지 : {user_num1 % user_num2}")

# 4. 평균 점수: 국어, 영어, 수학 점수(예: 80, 90, 75)를 변수에 담고 평균을 구하세요.
total_kor, total_eng, total_math = 80, 90, 75
average = (total_kor + total_eng +total_math) / 3
print(f"평균점수 : {average:.2f}점")

# 5. 섭씨/화씨 변환: 섭씨온도 30도를 화씨온도로 변환하여 출력하세요. (공식: F = C * 1.8 + 32)
celsius = 30
fahrenheit = celsius * 1.8 + 32
print(f"화씨온도 : {fahrenheit}")


print("\npart.2")
# Part 2: 조건문 (if/elif/else)
# 6. 홀짝 판별: 숫자를 입력받아 짝수면 "Even", 홀수면 "Odd"를 출력하세요.
user_num3 = int(input("숫자를 입력하세요 : "))
if user_num3 % 2 == 0 :
    print("Even")
else : 
    print("Odd")

# 7. 합격 여부: 점수가 60점 이상이면 "합격", 아니면 "불합격"을 출력하세요.
user_score = int(input("점수를 입력하세요 : "))
if user_score >= 60 :
    print("합격")
else : 
    print("불합격")

# 8. 학점 계산기: 점수에 따라 A(90이상), B(80이상), C(70이상), F(나머지)를 출력하세요.
user_unit = int(input("학점을 입력하세요 : "))
if user_unit >= 90 : 
    print("A")
elif user_unit >= 80 : 
    print("B")
elif user_unit >= 70 : 
    print("C")
else :
    print("F")

# 9. 배수 판별: 입력받은 숫자가 3의 배수이면서 동시에 5의 배수인지 확인하세요.
user_num4 = int(input("숫자를 입력하세요 : "))
if user_num4 % 3 == 0 and user_num4 % 5 == 0 :
    print("T")
else : 
    print("F")

    
# 10. 최댓값 찾기: max() 함수를 쓰지 말고, 세 개의 숫자 중 가장 큰 수를 if문으로 찾아 출력하세요.
a = 10
b = 25
c = 17

if a >= b and a >= c:
    print(a)
elif b >= a and b >= c:
    print(b)
else:
    print(c)

    
print("\npart.3")
# Part 3: 반복문 (for/while)
# 11. 1부터 10까지 합: for문을 사용하여 1부터 10까지의 합을 구하세요.
total = 0
for number in range(1,11) :
    total += number

print(total)


# 12. 구구단 출력: 사용자가 3을 입력하면 구구단 3단을 출력하세요.
dan = int(input("몇 단? >>"))
for dans in range(1,10) :
    print(f"{dan} * {dans} = {dan * dans}")


# 13. 카운트다운: while문을 사용하여 5부터 1까지 거꾸로 출력하고 마지막에 "발사!"를 출력하세요.
countDown = 5
while countDown >= 1 :
    print(countDown)
    countDown -= 1

print("발사!")

# 14. 별 찍기(기초): for문을 사용하여 별(*)을 1개부터 5개까지 늘려가며 출력하세요.
for star in range(1, 6) :
    print("*" * star)

# 15. 특정 숫자 건너뛰기: 1부터 10까지 출력하되 continue를 사용하여 5는 출력하지 마세요.
for i in range(1,11) : 
    if i == 5 :
        continue
    print(i)


print("\npart.4")
# Part 4: 리스트, 문자열 및 함수
# 16. 리스트 합계: [10, 20, 30, 40, 50] 리스트의 모든 요소의 합을 for문으로 구하세요.
numbers = [10, 20, 30, 40, 50]
total = 0
for i in numbers : 
    total += i

print(total)

# 17. 문자열 거꾸로: "Python"이라는 문자열을 뒤집어서 "nohtyP"으로 출력하세요 (슬라이싱 활용).
text = "Python"
rtext = text[::-1]
print(rtext)

# 18. 특정 글자 수 세기: "banana"에서 'a'가 몇 번 나오는지 count() 함수를 써서 구하세요.
fruit = "banana"
count_a = fruit.count("a")

print(f"{count_a}개")

# 19. 함수 만들기: 두 개의 숫자를 인자로 받아 더한 값을 반환(return)하는 add_numbers(a, b) 함수를 만드세요.

def add_numbers(a, b) : 
    return a + b

result = add_numbers(5, 2)
print(result)

# 20. 리스트 최댓값/최솟값: [5, 2, 9, 1, 7] 리스트에서 min(), max() 함수를 이용해 최솟값과 최댓값을 출력하세요.
num_minmax = [5, 2, 9, 1, 7]

print(min(num_minmax))
print(max(num_minmax))