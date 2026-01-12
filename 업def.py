import random

def show_rank(rank):
    print("\n--- 랭킹 ---")
    if len(rank) == 0:
        print("기록 없음\n")
    else:
        i = 0
        r = 1
        while i < len(rank) and i < 5:
            # rank[i] = [시도횟수, 이름]
            print(str(r) + "위", rank[i][1], str(rank[i][0]) + "회")
            r += 1
            i += 1
        print()

rank = []

while True:  # ===== 전체 게임 루프 (다시 도전하면 여기로) =====
    a = int(input("난이도 선택: 1. 쉬움 2. 보통 3. 어려움 / 메뉴: 4. 관리자모드 5. 도움말 6. 힌트 : "))

    # ===== 메뉴 처리 (게임 시작 전) =====
    if a == 4:
        rank = []
        print("랭킹이 초기화되었습니다.\n")
        continue
    elif a == 5:
        print("\n[설명서]")
        print("- 난이도를 고른 뒤 숫자를 맞추는 업다운 게임입니다.")
        print("- UP/DOWN 힌트로 정답을 맞추세요.")
        print("- 3번째, 5번째 시도에는 정답의 십의자리 힌트(c//10)가 나옵니다.")
        print("- 게임 중에도 'M'을 입력하면 메뉴를 열 수 있습니다.\n")
        continue
    elif a == 6:
        print("게임 시작 전이기 때문에 힌트가 없습니다.\n")
        continue

    # ===== 난이도 설정 =====
    if a == 1:
        n = 50
    elif a == 2:
        n = 100
    elif a == 3:
        n = 500
    else:
        print("잘못된 선택입니다.\n")
        continue

    c = random.randint(1, n)  # 정답
    b = 0  # 시도 횟수

    print(f"\n게임 시작! (1~{n})\n")

    # ===== 한 판 진행 =====
    while True:
        s = input("정답 입력 (메뉴는 M): ").strip()

        # ----- 게임 중 메뉴 -----
        if s.upper() == "M":
            m = input("메뉴 선택: 4. 관리자모드(랭킹초기화) 5. 도움말 6. 힌트 2. 랭킹보기 0. 돌아가기 : ").strip()

            if m == "4":
                rank = []
                print("랭킹이 초기화되었습니다.\n")
            elif m == "5":
                print("\n[도움말]")
                print("- 정답을 맞추면 이름/시도횟수가 랭킹에 저장됩니다.")
                print("- 시도횟수가 적을수록 높은 순위입니다.")
                print("- 3번째, 5번째 시도 힌트: c//10\n")
            elif m == "6":
                print("힌트:", c // 10, "\n")
            elif m == "2":
                show_rank(rank)
            else:
                print("게임으로 돌아갑니다.\n")
            continue

        # ----- 숫자 입력 처리 -----
        if not s.isdigit():
            print("숫자만 입력하세요. (메뉴는 M)\n")
            continue

        d = int(s)
        b += 1

        if d == c:
            print("정답!\n")
            e = input("이름을 입력하시오: ").strip()

            # ✅ 참고 코드 방식: [시도횟수, 이름]
            rank.append([b, e])
            rank.sort()  # ✅ 시도횟수 오름차순 자동 정렬

            print("\n[명예의 전당]")
            show_rank(rank)
            break

        elif d > c:
            print("DOWN\n")
        else:
            print("UP\n")

        # ===== 힌트 (정답 기준) =====
        if b == 3 or b == 5:
            print("힌트:", c // 10, "\n")

    # ===== 다시 도전 여부 =====
    x = input("다시 도전 (Y/N): ").upper()
    if x == "Y":
        print()
        continue  # ✅ 난이도 선택부터 다시
    else:
        print("\n[최종 명예의 전당]")
        show_rank(rank)
        break
