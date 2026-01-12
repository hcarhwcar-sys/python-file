# a=int(input("1 또는 2를 누르시오."))
# while a == 1: print("게임 시작")
# else: print("게임 종료")

x=input("1. 게임시작, 2. 게임종료")
while True:
    if x == "1":
        print("게임을 시작합니다.")
        x=input("1. 게임시작, 2. 게임종료")
    elif x == "2":
        print("게임을 종료합니다.")
        break