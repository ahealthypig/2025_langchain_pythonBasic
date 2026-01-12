# 같은 경로에 data.txt 파일을 만들고 문자열을 저장해보자
f = open("data.txt", "w", encoding = "utf-8")

f.write("안녕하세요\n")
f.write("파일에 저장됩니다\n")
f.write("세번째 줄입니다\n")

f.close()

print("파일 저장 완료!")