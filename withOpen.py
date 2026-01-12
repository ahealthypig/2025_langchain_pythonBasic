# with open 으로 파일 작성

with open("data.txt", "a", encoding="utf-8") as f :     # "a"  기존파일 수정
    f.write("자동으로 close됩니다\n")
    f.write("실무에서 즐겨찾기 하시면 좋습니다\n")

print("저장완료!")
