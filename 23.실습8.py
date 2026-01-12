import random 
a=random.randint(1,100)
b=0
while True:
        print("게임을 시작합니다.")
        b+=1
        print(a)
        if (a == 56): 
            print("정답입니다! {a}였고, 시도횟수는 {b}번이었습니다.")
            break
        elif (a < 56):
             print("더 높게 입력해주세요!")
print("게임 종료")
             
    
              
    

