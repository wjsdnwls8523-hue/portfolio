print("환영합니다. 파이썬 세상!")
"""
이건 주석이야
실행과는 상관없이 코드에 설명을 달 때 사용
작은 따옴표 3개를 연속으로 사용하면 여러 줄 주석을 달 수 있다
"""
# 이건 한 줄 주석이야
print("작업 계속")

# 변수 : 기억 장소의 이름 - 동적(객체의 값이 아니라 객체의 주소를 기억)
# 상수 : 기억 장소의 이름 - 정적
var1 = '안녕 전우진' #따옴표는 ",  또는 ' 둘 다 가능 #var1은 변수
print(var1) 
print(var1) 
Var1 = 56
print(Var1) #ctrl + ~ = 터미널 열고 닫기 #ctrl + 화살표 위 = 이전 명령어 #ctrl + 화살표 아래 = 다음 명령어
Var1 = 123
print(Var1)
print(Var1)
PI = 3.14 #상수는 대문자로 표기하는 것이 관례
print(PI)

a=10
print('a =', a)
print('"a ="', a)
print('a =', a)
b=20.5 #치환연산자 
c= b
print(a, b, c)
print('주소 출력:', id(a), id(b), id(c)) #id()는 주소를 출력하는 함수
print(a is b, a==b) #is는 주소를 비교하는 연산자
print(b is c, b==c) #==는 값 자체를 비교하는 연산자

aa= [100]
bb= [100]
print(aa is bb, aa==bb) 
print(id(aa), id(bb)) #리스트는 주소가 다르기 때문에 False, 값은 같기 때문에 True

print()
import keyword #외부 모듈 읽기 - 보조  기억장치에 저장된 모듈을 주기억 장치로 로딩 
print('키워드(예약어) 목록 : ', keyword.kwlist) #keyword 모듈의 kwlist 속성값 출력
# 주의: 예약어는 사용자 이름으로 사용할 수 없음

print()
print('/ntype(자료형) 확인') # /n : 다음행으로 이동(line skip)
print(5, type(5)) 
print(5.4, type(5.4))
print(3+4j, type(3+4j))
print(True, type(True))
print('kbs', type('kbs'))

print((1,), type((1,))) #튜플은 ,를 붙여야 함
print([1], type([1])) #리스트는 []로 묶어야 함
print({1}, type({1})) #집합은 {}로 묶어야 함
print({'key':3}, type({'key':3})) #딕셔너리는 {}