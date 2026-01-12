# for dan in range (2,5):
#     print(f"{dan}단")
#     for num in range(1,10):
#         print(f"{dan} X {num} = {dan*num}")


# n = int(input("몇 층 찍으시나요? "))
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()

# n = int(input("몇 층 찍으시나요? "))
# for i in range(n,0,-1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()

# #마름모
# n = int(input("몇 층 찍으시나요? "))
# for i in range(1, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()
# for i in range(n,0,-1):
#     for j in range(n - i):
#         print(" ", end="")
#     for j in range(2 * i - 1):
#         print("*", end="")
#     print()

#벽삼각형
# n = int(input("몇 층 찍으시나요?"))
# for i in range(1, n + 1):
#     print(f"i={i}")
#     for j in range(i):
#          print(f"j={j}")
#          print("*")

# 직각삼각형
# n = int(input("몇 층 찍으시나요?"))
# for i in range(1, n+1):
#     for j in range(i):
#          print("*", end=" ")
#     print()

#벽에 붙은 이등변삼각형
# n = int(input("몇 층 찍으시나요? "))

# mid = n // 2 + 1

# for i in range(1, mid + 1):
#     for j in range(i):
#         print("*", end="")
#     print()

# for i in range(mid - 1, 0, -1):
#     for j in range(i):
#         print("*", end="")
#     print()

#엑스자
n = int(input("크기 입력(홀수 추천): "))

for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()
