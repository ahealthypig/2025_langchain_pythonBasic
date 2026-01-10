print("문제.1")
# 문제 1. 학생 성적 관리 시스템
# 개념: 딕셔너리 + 리스트 + 함수 + 조건문
# 학생들의 이름과 점수가 저장된 딕셔너리가 있다.

# 요구사항
# 학생 5명의 이름과 점수를 score_data 딕셔너리에 저장한다.
# calculate_grade(score) 함수를 만들어
# A(90~), B(80~), C(70~), F(그 외) 를 반환한다.
# 모든 학생의 이름 / 점수 / 등급을 출력한다.
# 추가: 80점 이상 학생 이름만 담은 리스트 high_achievers를 만들어 출력한다.

score_data = {"고윤정" : 95, "김태리" : 65, "제니" : 80, "로제" : 75, "이효리" : 5}
              
def calculate_grade(score) :
    if score >= 90 : 
        return "A"
    elif score >= 80 : 
        return "B"
    elif score >= 70 : 
        return "C"
    else :
        return "F"

high_achievers = []

print("이름\t점수\t등급")
print("-" * 21)

for name, score in score_data.items() : 
    grade = calculate_grade(score)
    print(f"{name}\t{score}\t{grade}")

    if score >= 80 :
        high_achievers.append(name)

print(f"\n80점 이상 학생 목록 : {high_achievers}")



# -------------------------------------------------------------------------
print("\n문제.2")
# 문제 2. 카페 주문 금액 계산
# 개념: 리스트 + 튜플 + 반복문 + 조건문
# 카페 메뉴와 가격이 주어져 있고, 사용자가 여러 메뉴를 주문한다.

# 요구사항
# 메뉴는 다음과 같이 저장한다.
# menu = [("아메리카노", 3000), ("라떼", 4000), ("케이크", 5000)]
# 주문 메뉴 이름들을 리스트 orders에 저장한다.
# 주문 목록을 순회하며 총 금액을 계산한다.
# 메뉴판에 없는 메뉴는
# "OOO은 메뉴에 없습니다." 를 출력하고 계산에서 제외한다.
# 최종 총 금액을 출력한다.

menu = [("아메리카노", 3000), ("라떼", 4000), ("케이크", 5000)]
orders = ["아메리카노", "케이크", "에이드"]

total_price = 0

for order in orders :
    found = False

    for m in menu :
        name = m[0]
        price = m[1]
        
        if order == name :
            total_price += price
            found = True
            break

    if not found : 
        print(f"{order}(은)는 메뉴에 없습니다.")

print(f"총 주문금액 : {total_price}원")


# -------------------------------------------------------------------------

# 문제 3. 텍스트 단어 빈도 분석
# 개념: 문자열 + 리스트 + 딕셔너리 + 반복문
# 문장이 주어졌을 때 단어 등장 횟수를 분석한다.

# 요구사항
# 문장을 공백 기준으로 분리하여 단어 리스트를 만든다.
# word_count 딕셔너리에 각 단어의 등장 횟수를 저장한다.
# 가장 많이 등장한 단어와 그 횟수를 출력한다.


# -------------------------------------------------------------------------
print("\n문제.4")
# 문제 4. 장바구니 영수증 만들기
# 개념: 딕셔너리 + 리스트 + 함수 + 반복문
# 가격표와 구매 목록이 주어진다.

# 요구사항
# 가격표
# prices = {"apple": 1200, "banana": 800, "milk": 2500}
# 구매 목록
# cart = ["apple", "banana", "apple", "choco"]
# make_receipt(prices, cart) 함수를 만든다.
# 품목별 구매 개수를 딕셔너리로 집계
# 가격표에 없는 상품은
# "choco는(은) 판매하지 않습니다." 출력
# 총 결제 금액을 계산하여 반환
# 마지막에 "총 결제 금액: OOO원" 출력

prices = {"apple": 1200, "banana": 800, "milk": 2500}
cart = ["apple", "banana", "apple", "choco"]

def make_receipt(prices, cart):
    count_dict = {}
    total = 0

    for item in cart:
        if item in prices:
            total += prices[item]
            
            if item in count_dict:
                count_dict[item] += 1
            else:
                count_dict[item] = 1
        else:
            print(f"{item}는(은) 판매하지 않습니다.")

    return total

total_price = make_receipt(prices, cart)
print(f"총 결제 금액: {total_price}원")

# -------------------------------------------------------------------------

# 문제 5. 좌표 이동 시뮬레이터
# 개념: 튜플 + 리스트 + 함수 + 조건문 + 반복문
# 좌표 이동 명령을 순서대로 처리한다.

# 요구사항
# 시작 좌표는 (0, 0)
# 이동 명령 리스트
# moves = ["U", "U", "L", "R", "D", "X"]
# move_point(point, cmd) 함수 작성
# U: y+1, D: y-1, L: x-1, R: x+1
# 잘못된 명령은
# "잘못된 명령: X" 출력, 좌표 변화 없음
# 모든 명령을 처리한 후 최종 좌표 출력
