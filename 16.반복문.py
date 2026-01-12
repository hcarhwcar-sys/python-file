# for i in range(5): 
#     print("안녕하세요.")

# for i in range(5): 
#     print(f"{i+1}위입니다.")

# for i in range(1,6): 
#     print(f"{i}위입니다.")

# for i in range(3,6):
#     print(f"{100*i}", end="")

# for i in range(1,6,2): 
#     print(i)

# for i in range(3,100,3): 
#     print(i)

# for i in range(1,100):
#     if i%3==0:
#         print(i)

# n=int(input("몇 층 찍으시나요?"))
# for i in range(1,n+1):
#     print("*"*i)

# n=int(input("몇 층 찍으시나요?"))
# for i in range(1,n+1):
#     print("*"*(n+1-i))

n=int(input("몇 층 찍으시나요?"))
for i in range(1,2*n,2):
    print((" "*int((2*n-i)/2))+"*"*i)