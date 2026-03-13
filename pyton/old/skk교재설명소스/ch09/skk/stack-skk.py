class Stack: 
    #리스트를 이용하여 스택 생성 
    def __init__ (self): 
        self.top = [] 
    
    #스택 초기화 
    def clear(self): 
        self.top=[] 
    #PUSH 
    def push (self, item): 
        self.top.append(item) 
    #POP 
    def pop(self): 
        #if Stack is not empty 
        if not self.isEmpty(): 
        #pop and return 
            return self.top.pop() # return self.top.pop(-1) 
        else: 
            print("Stack underflow") 
            exit() 
    #스택에서 top의 값을 읽어온다 
    def peek(self): 
        if not self.isEmpty(): 
            return self.top[-1] #뒤에서부터 첫번째 -> 제일 마지막 항목
        else: 
            print("underflow") 
            exit() 
    #스택이 비어있는지 확인 
    def isEmpty(self): 
        return len(self.top)==0 

if __name__ == "__main__": 
    s = Stack() 
    s.push(1) 
    s.push(2) 
    s.push(3) 
    print(s.peek()) 
    print(s.pop()) 
    print(s.pop()) 
    print(s.pop()) 
    print(s.pop()) 

