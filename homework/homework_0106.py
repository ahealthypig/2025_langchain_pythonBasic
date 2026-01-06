"""
은행 적금 이자는 매월 낸 돈(월납입금)에 연이율과 예치 기간을 곱해 계산하며, 주로 단리 방식이 사용됩니다.
가장 쉬운 공식은 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12)이며,
이는 매달 낸 금액이 만기까지 남은 기간 동안 이자가 붙는 원리를 반영한 것입니다. 이자소득세(15.4%)는 별도로 공제됩니다. 

## 단리식 적금 이자 계산 (가장 일반적)
원리: 매월 납입한 금액이 만기까지 남은 개월 수에 비례하여 이자를 받는 방식.
공식: 총이자 = 월납입금 x 연이율 x {납입개월 수 x (납입개월 수 + 1)} ÷ (2 x 12).
예시: 월 100만 원, 연 5% 금리, 12개월 적금 시
총 납입액: 100만 원 x 12개월 = 1,200만 원.
총 이자(세전): 100만 원 x 0.05 x {12 x (12+1)} ÷ 24 = 약 325,000원 (계산기로 확인 필요).
Tip: 처음 낸 돈은 12개월치 이자를, 마지막에 낸 돈은 1개월치 이자를 받는 식입니다. 
"""

# 위 공식을 이용하여, 유저에게 목표금액, 연 이자율, 월 납입 가능 금액을 입력 받아, 목표금액을 달성 하려면 몇 개월 동안 적금을 넣어야 하는지(세후)
# 계산 가능한 프로그램을 만드세요.

'''
income_tax = float(input("이자 소득세(%) >>")) / 100
target_money = int(input("목표금액을 입력하세요(단위:만 원) >> "))
year_interest = float(input("기본금리(단리이자 %) >> ")) / 100
month_money = int(input("월 납입 금액(단위:만 원) >> "))



what_month = 0
i = 1

print("")

while i < 2400 :
    what_month += i
    i += 1

print(what_month)

total_interest = month_money * year_interest * (what_month * (what_month + 1)) / (2 * 12) - (income_tax / 100)

print(f"총 이자는 {total_interest:.3f}만 원입니다.")

'''

# ----------------------- AI 참고 ---------------------------

tax = float(input("이자소득세율(%) (예: 15.4) >> ")) / 100
target = float(input("목표금액(만 원, 세후 만기수령액 기준) >> "))
r = float(input("연이율(%, 단리) >> ")) / 100
p = float(input("월 납입금(만 원) >> "))

print("")

n = 0
principal = 0.0
interest_pre = 0.0
interest_after = 0.0
total_after = 0.0

while total_after < target:
    n = n + 1
    principal = p * n
    interest_pre = p * r * (n * (n + 1)) / (2 * 12)   # 단리 적금 세전 총이자 [web:1]
    interest_after = interest_pre * (1 - tax)         # 세후 이자(이자에 세율 적용) [web:15]
    total_after = principal + interest_after

print(f"필요 납입기간: {n}개월")
print(f"총 납입원금: {principal:.3f}만 원")
print(f"총 이자(세전): {interest_pre:.3f}만 원")
print(f"총 이자(세후): {interest_after:.3f}만 원")
print(f"만기수령액(세후): {total_after:.3f}만 원")



