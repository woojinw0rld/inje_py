text = "hello"

temp=reversed(text) #<reversed object at 0x000001213F5486D0>, 출력하려면 list() 로 변환환
print(list(temp))
reversed_text = "".join(reversed(text))
print(reversed_text)  # "olleh"
