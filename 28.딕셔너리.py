student={"name":"임헌우", "age":28, "grade": 4}
print("이름:", student["name"])

person={"name":"임헌우","age":28}
for i in person:
    print(k) #key
    print(person[k]) #value

students=[
    {"name":"민수", "score":80},
    {"name":"성민", "score":60},
    {"name":"은혁", "score":70}
          ]
for s in students: 
    s={"name":"민수", "score":80}
    print(s["name"],s["score"])
total=0
for s in students:
    total += s["score"]
print("평균 점수:", total/len(students))
if student["grade"]>=3: 
    student["result"]="우수 학생"
else: 
    student["result"]="보통 학생"
print(student)
person={"name":"임헌우", "age":28, "grade": 4}
print(person.keys())
print(person.values())
print(person.items())

for k, v in person.items():
    print(k,v)