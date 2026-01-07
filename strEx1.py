a = 'Hello'
b = 'Python'
print(a + ", " + b)

print("\"평범\"의 연속은 \"비범\"이다")
print('가는말이 고와야 \n \'오는말\'이 곱다')

# 문자열 인덱싱
a = 'Hello'
print(a[0])  # H
print(a[3])  # l

# 문자열 슬라이싱(slicing) : 부분 문자열을 얻게된다.
# 변수명[시작 인덱스 : 끝 인덱스]  (끝 인덱스는 포함 안 됨)
a = "Hello world"
print(a[1:4])  # ell
print(a[6:9])  # wor

print(a[6:])  # world  (끝 인덱스를 생략하면 마지막 문자까지 모두 슬라이싱)
print(a[:5])  # Hello  (시작 인덱스를 생략하면 0번째 위치부터 시작 함)

# 문자열 인덱싱할 때 범위를 벗어나는 경우 오류(string index pu of range) 발생
# print(a[11])  오류
print(a[3:11])

# 아래는 오류 : 파이썬에서의 문자열은 값을 변경할 수 없는 불편(immutable) 객체이기 때문
# a[3] = 'b'












