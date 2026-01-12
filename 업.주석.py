import random  # 난수 생성을 위한 random 모듈 불러오기

def show_rank(rank):
    print("\n--- 랭킹 ---")  # 랭킹 제목 출력
    if len(rank) == 0:      # 랭킹 리스트가 비어 있는 경우
        print("기록 없음\n")  # 기록 없음으로 출력
    else:
        i = 0               # 리스트 인덱스
        r = 1               # 출력할 순위 번호
        while i < len(rank) and i < 5:  # 최대 5위까지만 출력
            print(str(r) + "위", rank[i][1], str(rank[i][0]) + "회")  # 이름/시도횟수 출력
            r += 1           # 순위 증가
            i += 1           # 다음 랭킹으로 이동
        print()

rank = []  # 전체 게임에서 유지되는 랭킹 리스트

while True:  # ===== 전체 게임 루프 (프로그램 종료 전까지 반복) =====

    # ===== 메뉴 입력(난이도/메뉴) 예외처리 =====
    try:
        a = int(input(
            "난이도 선택: 1. 쉬움 2. 보통 3. 어려움 / "
            "메뉴: 4. 관리자모드 5. 도움말 6. 힌트 7. 랭킹 보기: "
        ).strip())  # 입력값 공백 제거 후 정수 변환
    except ValueError:  # 숫자가 아닌 값 입력 시 예외 처리
        print("숫자를 입력하세요.\n")
        continue
    else:
        if a not in (1, 2, 3, 4, 5, 6, 7):  # 허용되지 않은 메뉴 번호
            print("잘못된 선택입니다.\n")
            continue

    # ===== 메뉴 처리 (게임 시작 전) =====
    if a == 4:  # 관리자 모드: 랭킹 초기화
        rank = []
        print("랭킹이 초기화되었습니다.\n")
        continue

    elif a == 5:  # 도움말 출력
        print("\n[설명서]")
        print("- 난이도를 고른 뒤 숫자를 맞추는 업다운 게임입니다.")
        print("- UP/DOWN 힌트로 정답을 맞추세요.")
        print("- 3번째, 5번째 시도에는 정답의 십의자리 힌트(c//10)가 나옵니다.")
        print("- 게임 중에도 'M'을 입력하면 메뉴를 열 수 있습니다.\n")
        continue

    elif a == 6:  # 게임 시작 전 힌트 요청
        print("게임 시작 전이기 때문에 힌트가 없습니다.\n")
        continue

    elif a == 7:  # ✅ (수정) 랭킹 보기: 데이터 있으면 출력, 없으면 안내
        if len(rank) == 0:
            print("게임 시작 전이기 때문에 랭킹이 없습니다.\n")
        else:
            show_rank(rank)
        continue

    # ===== 난이도 설정 =====
    if a == 1:
        n = 50   # 쉬움: 1~50
    elif a == 2:
        n = 100  # 보통: 1~100
    else:
        n = 500  # 어려움: 1~500

    c = random.randint(1, n)  # 정답 난수 생성
    b = 0                     # 시도 횟수 초기화

    print(f"\n게임 시작! (1~{n})\n")

    # ===== 한 판 진행 =====
    while True:
        s = input("정답 입력 (메뉴는 M): ").strip()  # 사용자 입력 받기, 공백 제거

        # ----- 게임 중 메뉴 처리 -----
        if s.upper() == "M":  # 메뉴 호출, 대문자 변환
            m = input(
                "메뉴 선택: 4. 관리자모드(랭킹초기화) "
                "5. 도움말 6. 힌트 7. 랭킹보기 0. 돌아가기 : "
            ).strip()

            if m == "4":
                rank = []  # 랭킹 초기화
                print("랭킹이 초기화되었습니다.\n")

            elif m == "5":
                print("\n[도움말]")
                print("- 정답을 맞추면 이름/시도횟수가 랭킹에 저장됩니다.")
                print("- 시도횟수가 적을수록 높은 순위입니다.")
                print("- 3번째, 5번째 시도 힌트: c//10\n")

            elif m == "6":
                print("힌트:", c // 10, "\n")  # 십의자리 힌트 제공

            elif m == "7":
                # 게임 중에는 '기록 없음'이라도 show_rank가 처리해줌
                show_rank(rank)

            elif m == "0":
                print("게임으로 돌아갑니다.\n")

            else:
                print("잘못된 선택입니다. 게임으로 돌아갑니다.\n")

            continue

        # ----- 숫자 입력 예외처리 -----
        try:
            d = int(s)  # 입력값을 정수로 변환
        except ValueError:
            print("숫자만 입력하세요. (메뉴는 M)\n")
            continue
        else:
            if d < 1 or d > n:  # 입력값 범위 검사
                print(f"범위를 벗어났습니다. 1~{n} 사이로 입력하세요.\n")
                continue

        b += 1  # 시도 횟수 증가

        if d == c:  # 정답인 경우
            print("정답!\n")

            # ----- 이름 입력 예외처리 -----
            while True:
                e = input("이름을 입력하시오: ").strip()  # 공백 제거
                if e == "":
                    print("이름은 비워둘 수 없습니다. 다시 입력해주세요.\n")
                    continue
                break

            rank.append([b, e])  # [시도횟수, 이름] 저장
            rank.sort()          # 시도 횟수 기준 오름차순 정렬

            print("\n[명예의 전당]")
            show_rank(rank)
            break

        elif d > c:
            print("DOWN\n")  # 입력값이 정답보다 클 때
        else:
            print("UP\n")    # 입력값이 정답보다 작을 때

        # ===== 자동 힌트 제공 =====
        if b == 3 or b == 5:
            print("힌트:", c // 10, "\n")

    # ===== 다시 도전 여부 예외처리 =====
    while True:
        x = input("다시 도전 (Y/N): ").strip().upper()  # 공백 제거, 대문자 변환
        if x in ("Y", "N"):
            break
        print("Y 또는 N으로 입력해주세요.\n")

    if x == "Y":
        print()
        continue  # 새로운 게임 시작
    else:
        print("\n[최종 명예의 전당]")
        show_rank(rank)
        break  # 프로그램 종료
