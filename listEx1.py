import random   # import는 제일 위에 실행하는게 일반적

# 리스트 기본 문법

aa = []  # 빈 리스트 생성
print(aa)

for i in range(0, 100) : 
    aa.append(i)

print(aa)
print(len(aa))

list1 = ["apple", "banana", "grape", "watermelon"]
for fruit in list1 : 
    print(fruit)

# 1 ~ 100까지의 랜덤한 수 10개를 list2라는 리스트에 저장하세요.
list2 = []
for i in range(10) :
    list2.append(random.randrange(1,101))
print(list2)


# 다양한 리스트 학습.


dd = [10, 20, "파이썬", 3.14, False, None]
print(dd)   # 파이썬의 리스트에는 다양한 데이터 타입을 저장할 수 있다.

# 인덱싱
print(dd[2])
print(dd[-2])
print(dd[5])

# 슬라이싱  ([시작값 : 끝값+1 : 건너뜀])
print(dd[1:4])
print(dd[:6])   # 시작값 생략하면 0부터 시작
print(dd[3:])   # 종료값 끝까지
print(dd[1:4:2])    # 슬라이싱할 때 마지막 3번째 매개변수는 건너뛰기

aa = [1, 2, 3]
bb = [10, 20, 30]
print(aa + bb)  # 리스트 aa와 bb 연결
print(aa * 5)   # aa 리스트를 5번 연결

aa[2] = 30
print(aa)


# 리스트 조작 함수
# append() : 리스트의 맨 뒤에 항목 추가, 리스트명.appent(값)
aa.append(5)
print(aa)

# pop() : 리스트의 맨 뒤에 항목 삭제, 리스트명.pop()
aa.pop()
print(aa)

# insert() : 지정된 위치에 값을 삽입, 리스트명.insert(위치, 값)
aa.insert(1, -2)
print(aa)

# index() : 지정된 값의 index 반환, 리스트명.index(찾을 값)
print(aa.index(-2))

# remove() : 리스트에서 지정된 값 삭제, 지정된 값이 여러개면 첫 번째 값만 지움
aa.remove(-2)
print(aa)

# count() : 리스트에서 해당 값의 갯수를 셈, 리스트명.count(찾을 값)
aa.insert(2, 1)
print(aa)
print(aa.count(1))

# del() : 리스트에서 해당 index의 항목 삭제 .del(리스트명[위치])
del(aa[1])
print(aa)

# len() : 해당 리스트의 전체 항목 갯수 세기, len(리스트명)
print(len(aa))

# 리스트 컴프리헨션(단축수식)
list3 = [i * 5 for i in range(5)]
print(list3)


# Q. 3의 배수를 갖는 리스트를 만드는데 원소는 7개
list4 = [i * 3 for i in range(1, 8)]
print(list4)

# 2차원 리스트 : 리스트 안에 또다른 리스트를 넣는 것으로 다차원 리스트를 만들 수 있다
aa = [[10, 20, 30], [1, 2, 3,], [1.1, 2.2, 3.3]]
print(aa[1][1]) # 1행 1열
print(aa[2][1]) 
print(aa[0][2])


bb = [[1, 2, 3, 4],
      [5, 6],
      [7, 8, 9]]
print(bb)


foods = ['짜장', '떡볶이', '라면', '피자', '치킨']
sides = ['단무지', '오뎅', '김치']

for food, side in zip(foods, sides) :
    print(f"{food}(은)는 {side}(이)가 있어야 제맛!")

    










