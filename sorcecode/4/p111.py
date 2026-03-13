text = " Hello World\n\t\r"
testText="Hello"
print("Hello" in " Hello World")
print("Hello" in text)
print(testText in text)
#print("Hello".in(text)) #  없다
print(text.find("Hello"))  # 0  (0번째 인덱스에서 찾음)
print(text.find("Hi"))     # -1 (없음)



print("Hello World".count("o"))
print(text.count("o"))	 # 서브 문자열이 나오는 횟수
print(text.lower()) 		# 소문자로 만든다.
print(text.strip()+"Test")  
print(text.strip(' \t\n\r')+"Test")  #default : trim all kinds of white space
print(text.rstrip()+"Test") # For whitespace on the right side
print(text.lstrip()+"Test") 