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

while True:  # ===== 전체 게임 루프 =====

    # ===== 메뉴 입력(난이도/메뉴) 예외처리 =====
    try:
        a = int(input("난이도 선택: 1. 쉬움 2. 보통 3. 어려움 / 메뉴: 4. 관리자모드 5. 도움말 6. 힌트 : ").strip())
    except ValueError:
        print("숫자를 입력하세요.\n")
        continue
    else:
        if a not in (1, 2, 3, 4, 5, 6):
            print("잘못된 선택입니다.\n")
            continue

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
    else:  # a == 3
        n = 500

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
            elif m == "0":
                print("게임으로 돌아갑니다.\n")
            else:
                print("잘못된 선택입니다. 게임으로 돌아갑니다.\n")
            continue

        # ----- 숫자 입력 예외처리 (try-except-else) -----
        try:
            d = int(s)
        except ValueError:
            print("숫자만 입력하세요. (메뉴는 M)\n")
            continue
        else:
            # 범위 체크도 성공 흐름(else)에서 처리
            if d < 1 or d > n:
                print(f"범위를 벗어났습니다. 1~{n} 사이로 입력하세요.\n")
                continue

        b += 1

        if d == c:
            print("정답!\n")

            # ----- 이름 입력 예외처리(빈 입력 방지) -----
            while True:
                e = input("이름을 입력하시오: ").strip()
                if e == "":
                    print("이름은 비워둘 수 없습니다. 다시 입력해주세요.\n")
                    continue
                break

            rank.append([b, e])
            rank.sort()  # 시도횟수 오름차순 정렬

            print("\n[명예의 전당]")
            show_rank(rank)
            break

        elif d > c:
            print("DOWN\n")
        else:
            print("UP\n")

        # ===== 힌트 =====
        if b == 3 or b == 5:
            print("힌트:", c // 10, "\n")

    # ===== 다시 도전 여부 예외처리 =====
    while True:
        x = input("다시 도전 (Y/N): ").strip().upper()
        if x in ("Y", "N"):
            break
        print("Y 또는 N으로 입력해주세요.\n")

    if x == "Y":
        print()
        continue
    else:
        print("\n[최종 명예의 전당]")
        show_rank(rank)
        break
