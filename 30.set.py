s={10,20,20,30}
print(s)
names=["민수", "철수", "민수"]
unique=set(names)
print(unique)
# 셋으로 바꿔서 중복 제거

# 소괄호 튜플을 리스트나 셋으로 바꿔서 하는 것도 가능

# remove로 삭제 (없으면 에러)

s.update([1,2,3])
s.remove(3)
print(s)

s.discard(99) # 없으면 무시

x=s.pop() 
print(x)
print(s)
# 임의의 값을 삭제를 해서 출력

print(20 in s) 
#있나 없나 판단

a={1,2,3}
b={3,4,5}

print(a|b)
#합집합 | 교집합 & 차집합 - 대칭차집합 ^
if a > 5 | b < 5: 

print("" or "문자") #앞이 비어있으면 뒤를 선택
print("문" or "문자") #앞이 있으면 앞
print(0 and 999) #앞이 false면 앞을 반환
print(10 and 999) #앞이 트루면 뒤를 반환

#좌석 배치 변경 전후
before={("A",1),("A",2),("B",1)}
after={("A",1),("B",1)}
print("공통좌석:", before&after)
#사라진 b-a
#추가된 a-b
#변경된 b^a
