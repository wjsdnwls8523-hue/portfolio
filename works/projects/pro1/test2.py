#연산자
#치환 연산자
v1=3
v1=v2=v3=5
print(v1, v2, v3)

v1 = 10,20,30
print('v1 =', v1) #v1: (10, 20, 30) - 튜플로 묶임

v1, v2 = 10, 20
print(v1,v2)
v2,v1 = v1, v2 #  기억장소의 값 맞교환
print(v1,v2)

print('값 할당 packing')
v1, *v2 = 1,2,3,4,5 #할당
print(v1,v2) #v1: 1, v2: [2, 3, 4, 5]
*v1, v2=[1,2,3,4,5] #unpacking
print(v1, v2)
*v1, v2, v3 = 1,2,3,4,5
print(v1, v2, v3)
v1, *v2, v3 = 1,2,3,4,5
print(v1, v2, v3)
v1, v2, *v3 = 1,2,3,4,5
print(v1, v2, v3)
# *v1, v2, *v3 = 1,2,3,4,5 #SyntaxError: two starred expressions in assignment

print(format(123.45678, '10.3f'))
print(format(123.45678, '10.3'))

name = "마우스"; price = 5000;
print(f"이름:{name}, 가격:{price}")  # 이름:마우스, 가격:5000
print('abc')
print('def')
print('abc', end=' ') # end=' ' : 줄바꿈 대신 공백으로 출력
print('def')


print('연산자 연습 계속')
print(5+3, 5-3, 5*3, 5/3, 5//3, 5%3, 5**3) # // : 몫, % : 나머지, ** : 제곱
#      8, 2, 15, 1.6666666666666667, 1, 2, 125
print(divmod(5,3)) # divmod() : 몫과 나머지를 튜플로 반환
print(3+4 *5, (3+4)*5) # 연산자 우선순위 : () -> ** -> 단항 -> *, / -> +,- -> 비교 -> not -> and -> or -> =

print('관계 연산자')
print(5 > 3, 5 ==3, 5!=3) # True, False, True

print('논리 연산자')
print(5>4 and 4<3, 5>4 or 4<3, not(5>=4)) # False, True, False

print('문자열 더하기')
print('한' + '국' + '만세') 
print('한' * 5) # 문자열 반복

print('누적')
a = 10
a = a +1
a += 1
print('a는', a)
print(f'a는, {a}')

print('부호 변경 :', a, a * -1, -a,--a,---a) # --a : 2번 부호 변경, a와 동일

print('boolean 연산자 :', bool(123), bool(1), bool(-3.5)) #true
print('boolean 연산자 :', bool(0), bool(0.0), bool(False), bool(None)) #false
print('boolean 연산자 :', bool([]), bool({}), bool(set())) #false # 0이외의 값이 나오면 true, 0이 나오면 false

print('이스케이프 문자 - escape character - 특별한 의미를 표현하기 위한 문자 조합')
print('aa\tbb') #aa      bb
print(r'aa\tbb')#aa\tbb (r : raw string - 이스케이프 문자를 무시하고 그대로 출력)
print('aa\bbb')  # \n : 줄바꿈
print(r'aa\bbb')
print('aa\nbb')
print(r'aa\nbb')
print('c:\a\abc.txt') # \a : 경고음
print('c:\n\abc.txt')