# 날짜를 사용자에게 입력 받는다.(년(4자리)/월/일 형식)
# 오늘 날짜까지 며칠이 지났는지 출력한다.

from datetime import datetime, date, time, timedelta


# 유저한테 값을 입력 받는다.
user = input("날짜를 입력하세요(yyyy/m/d) : ")
print(user)


# / 기준으로 값을 끊어서 얻을 수 있게 만든다.  split 함수 활용 ---> 리스트 형식으로 얻는다.
tmpList = user.split('/')
print(tmpList)

# date 함수를 활용하여 값을 정리한다.
user = date(int(tmpList[0]), int(tmpList[1]), int(tmpList[2]))
print(user)

# 오늘 날짜를 구한다.
today = date.today()

diffDays = (today - user).days

print(" 결과 ")
print(diffDays, "일 지났습니다!")
