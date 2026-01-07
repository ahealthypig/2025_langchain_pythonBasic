# 과제 : 학생들의 평균 및 학점 구하기

# 리스트 활용해서 변수 만들기
class_score = [
    [1, "차승원", 90, 88, 96],
    [2, "강동원", 93, 85, 55],
    [3, "고현정", 77, 88, 98],
    [4, "김태리", 86, 32, 80],
]

# 표 그리드 만들기
print("-" * 50)

# 표 헤드 범위 정하기
print(f"{'학번':<1} {'이름':<8} {'국어':<2} {'영어':<2} {'수학':<3} {'총점':<4} {'평균':<4} {'학점':<1}")

# 표 그리드 만들기
print("-" * 50)

# s에 class_score 변수 담고, 총점과 평균 구하는 식 정하기
for s in class_score : 
    num, name, kor, eng, math = s
    total = kor + eng + math
    avg = total / 3

    # 학점기준 정하기   (원하는 기준이면 여기만 바꾸면 됨)
    if avg >= 90 :
        g = "A"
    elif avg >= 80 :
        g = "B"
    elif avg >= 70 :
        g = "C"
    elif avg >= 60 :
        g = "D"
    else:
        g = "F"
    
    # 내용 표에 맞춰서 범위 정하기
    print(f"{num:<4} {name:<6} {kor:>4} {eng:>4} {math:>4} {total:>5} {avg:>7.2f} {g:>4}")

# 표 그리드 만들기
print("-" * 50)
