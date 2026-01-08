# 1 ~ 45까지의 랜덤한 수 6개를 출력하여 로또 번호를 발생시키는 프로그램
# 단, 한번 나왔던 값은 다시 나올 수 없다.
# 단, 로또 추첨이 되었던 번호인지 아닌지 판단하는 함수 isDuplicate()를 작성하여,
# 그 함수를 이용하는 방식으로 프로그램을 작성하세요.

import random

def isDuplcate(num) : 
    return num in lotto 


lotto = []      # 로또 번호 저장 될 리스트

while len(lotto) < 6 :  # 로또 번호가 6개가 저장될 때 까지 반복
    num =random.randint(1, 45)  # 1~45까지의 랜덤 번호 추첨    
    print(isDuplcate(num))
    if isDuplcate(num) :
        continue        # skip
    else :      # 중복되지 않음
        lotto.append(num)   # 저장


lotto.sort()    # 이쁘게 정렬
print('이번 주 로또 번호 : ', lotto)



# ----------------------------------------------- 내가 함...ㅎㅋ
# # lottoNum이 n이랑 같다면 True
# def isDuplicate(lottoNum, n) :
#     if n in lottoNum : 
#         return True
#     else : 
#         return False

# # 추첨 된 번호를 담을 통을 만든다.
# lottoNum = []
# # 1~45까지의 숫자를 랜덤으로 추출한다.
# for i in range(6) :
#     lottoNum.append(random.randrange(1,46))
# print(lottoNum)


# # 로또 번호는 랜덤으로,
# lottoNum = sorted(random)

# print("로또 추천번호 : ", lottoNum)