import random

# 추첨 함수
def draw_lotto(history, count):
    lotto = []

    while len(lotto) < 6:
        n = random.randint(1, 45)
        if n not in lotto:
            lotto.append(n)

    lotto.sort()
    count += 1

    print(count, "회:", end=" ")
    for x in lotto:
        print(x, end=" ")
    print()

    # 이력 저장 (회차, 번호)
    history.append(lotto.copy())

    return count


# 이력 출력 함수
def show_history(history):
    if len(history) == 0:
        print("이력이 없습니다.")
        return

    y = 0
    while y < len(history):
        print(y + 1, "회:", end=" ")
        i = 0
        while i < 6:
            print(history[y][i], end=" ")
            i += 1
        print()
        y += 1


# 메인 메뉴
def main():
    count = 0
    history = []

    while True:
        menu = int(input("메뉴: 1) 추첨 2) 이력 보기 3) 종료: "))

        if menu == 1:
            count = draw_lotto(history, count)

        elif menu == 2:
            show_history(history)

        elif menu == 3:
            print("종료")
            break

        else:
            print("1~3 중에서 선택하세요.")


# 실행
main()
