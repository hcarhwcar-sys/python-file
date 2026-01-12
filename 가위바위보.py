import random

c = ["가위", "바위", "보"]
v = 0   # 사용자 승리 수
l = 0   # 사용자 패배 수

while v < 2 and l < 2:
    a = random.choice(c)   # 컴퓨터 선택
    b = int(input("게임 시작 1. 가위 2. 바위 3. 보: "))

    if b == 1:
        user = "가위"
    elif b == 2:
        user = "바위"
    elif b == 3:
        user = "보"
    else:
        print("잘못된 입력입니다.")
        continue

    print("컴퓨터:", a)

    if user == a:
        print("무승부")
    elif (user == "가위" and a == "보") or \
         (user == "바위" and a == "가위") or \
         (user == "보" and a == "바위"):
        print("승리")
        v += 1
    else:
        print("패배")
        l += 1

    print(f"현재 전적 ▶ 승:{v} 패:{l}\n")

# 최종 결과
if v == 2:
    print("🎉 사용자 최종 승리")
else:
    print("💀 사용자 최종 패배")

print("게임 종료")
