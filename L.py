count=0
while True:
     menu=int(input("메뉴: 1) 추첨 2) 이력 보기 3) 종료"))
     history=[]
     if menu==1:
        lotto=[]
        while len(lotto)<6:
            import random
            n=random.randint(1,45)
            if n not in lotto:
                lotto.append(n)
            lotto.sort()
        count+=1
        print(count,"회:", end=" ")
        history.append(count)
        history.append(lotto)
        for x in lotto:
            print(x, end=" ")
        print()
     elif menu==2:
        for y in range(count):
            print(y+1, "회:", end=" ")
            for i in range(0,5):
                print(lotto[i], end=" ")
            print() #줄 바꿈
     else: 
        print("종료")
        break
