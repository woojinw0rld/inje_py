from functools import reduce
text = "hello"
reversed_text = reduce(lambda x, y: y + x, text)
print(reversed_text)  # "olleh"
