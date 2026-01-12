""" nums=[1,2,3] 리스트: 순서가 있고, 값을 바꿀 수 있다.
num=(1,2,3) 튜플: 순서가 있지만, 값을 바꿀 수 없다.
person={"name1": "김병철", "name2": 홍길동"} 딕셔너리: 이름:값
u={1,2,3} 셋: 중복을 허용하지 않는 구조이다.

nums=[1,2,3]
print(nums[1])
print(nums[2])

nums[2] = 25
print(nums)
nums2=[34,23,78]
print(nums+nums2)
print(type(nums))
for n in nums2:
    print(n*3)
for n in range(len(nums2)):
print(n*4)

 """

# nums=[10,20,30,40,50]
# print(nums[1:4])
# print(nums[:4])
# print(nums[2])
# print(nums[2:])
# print(nums[::2])
# print(nums[::-1])


scores = [70,75,65,43,14]
r_scores=scores[-3:] #왜 그렇게 되는지 질문하기 # -3 계산이랑 뭐가 다른지
print(r_scores)

nums=[]
nums.append(12)
nums.append("임헌우")
nums.append([10,20])
print(nums)

#인덱스 번호 012 2번 인덱스에서 10만 꺼낸다 하면
print(nums[2][1])
#type으로 부르면 인덱스만 나옴 nums로 해야 정수만 깔끔하게 나옴

#어펜드는 값을 단일로 추가하거나 대괄호, 소괄호, 딕셔너리 등 추가

nums.insert(0,20)
print(nums)
#인서트는 원하는 위치에 값을 끼워넣어줌 0위치에 20값을 넣음

nums.extend([10,20])
print(nums)
#익스텐드로 연장

nums.extend(["임헌우"])
print(nums)
#대괄호 안에 문자를 넣어야 안 끊어지고 들어감

scores= [70,75,65,43,14]
for s in scores:
    if s >=75: 
        nums.append(s)
print(nums)

#삭제
nums.remove(20)
print(nums)

#삭제2
last=nums.pop(2) #저장 후 삭제
nums.pop(3) #삭제
print(last)
print(nums)
#팝=휴지통에 넣어놨다가 필요하면 꺼내 쓴다 
#라스트가 휴지통

#쉬프트 딜리트 누르면 휴지통

#삭제3
del nums [0]
print(nums)
#그 값 자체가 재사용할 수 없는 상태로 삭제

""" nums.clear()
print(nums)
 """
#리스트 길이 확인-len
print(len(nums)) #정수-range(len*)
#개수(탐색)-count
print(nums.count(12))

#위치 찾기(탐색)-index
# print(nums.index(12))

#순서 정렬
nums=[30,10,20]
nums.sort(reverse=False)
print(nums)
#false 오름차순 / true 내림차순

nums=[30,10,20]
nums.reverse()
print(nums)

