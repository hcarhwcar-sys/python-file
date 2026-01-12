import random

c = ["가위", "바위", "보"]

def rsp_result(user, com):
    if user == com:
        return "draw"
    elif (user == "가위" and com == "보") or \
         (user == "바위" and com == "가위") or \
         (user == "보" and com == "바위"):
        return "win"
    else:
        return "lose"


# 1단계: 가위바위보로 선공 정하기
while True:
    com = random.choice(c)
    b = int(input("가위바위보 1.가위 2.바위 3.보: "))

    if b not in [1, 2, 3]:
        print("잘못된 입력입니다.")
        continue

    user = c[b - 1]
    print("컴퓨터:", com)

    result = rsp_result(user, com)

    if result == "draw":
        print("무승부! 다시.")
    elif result == "win":
        attacker = "user"
        print("당신이 선공입니다!")
        break
    else:
        attacker = "com"
        print("컴퓨터가 선공입니다!")
        break


# 2단계: 묵찌빠
while True:
    com = random.choice(c)
    b = int(input("묵찌빠 1.묵(가위) 2.찌(바위) 3.빠(보): "))

    if b not in [1, 2, 3]:
        print("잘못된 입력입니다.")
        continue

    user = c[b - 1]
    print("컴퓨터:", com)

    if user == com:
        if attacker == "user":
            print("🎉 묵찌빠! 당신의 최종 승리!")
        else:
            print("💀 묵찌빠! 컴퓨터 승리!")
        break
    else:
        result = rsp_result(user, com)
        if result == "win":
            attacker = "user"
            print("공격권 → 당신")
        else:
            attacker = "com"
            print("공격권 → 컴퓨터")
