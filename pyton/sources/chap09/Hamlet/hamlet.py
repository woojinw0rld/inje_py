word_dic={} ## 텍스트 파일을 한 줄씩 읽어서
with open("hamlet.txt",'r') as fr:
    for line in fr:
        ## 한 줄을 소문자로 만들고 공백으로 잘라서 for 문으로 하나씩 뽑습니다        
        for word in line.lower().strip().split():
            ## 단어가 dictionary에 등록 되어 있다면 카운트를 올려주고            
            if word in word_dic:
                word_dic[word] += 1
            ## 단어가 dictionary에 없다면 등록하고 카운트를 1로 등록합니다. 
            else:
                word_dic[word]=1
## sorted 함수로 dictionary의 items() 메서드로 반환된 튜플을 정렬해 줍니다
word_list = sorted(word_dic.items(), key=lambda x: x[1], reverse=True)
## 상위 10개를 뽑으면...
print(word_list[:10])
