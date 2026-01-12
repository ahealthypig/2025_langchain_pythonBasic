# seoul_temp.csv 를 읽어보자

f = open("seoul_temp.csv", "r", encoding = "utf-8")

content = ""
for line in f : 
    content += line
f.close()

print(content)