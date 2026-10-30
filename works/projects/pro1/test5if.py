#조건 판단문 if
var=1

if var >= 3:
    print("크네")
    print("흠 크군") #같은것을 출력하려면 들여쓰기 칸 수가 동일해야한다.
print()
if var >= 3:
    print("크구나")
else:
    print("작구나")
print()
money=200
age=35

if money >= 500:
    item = "사과"
    if age <= 30:
        msg = "참 참"
    else:
        msg = "참 거짓"
else:
    item = "복숭아"
    if age >= 20:
        msg="거짓 참"
    else:
        msg = "거짓 거짓"
print(f"중복 if 수행 후 결과 : {item} {msg}")

print()
# data = input('점수입력:') #입력장치 
# print(int(data), type(int(data)))
# print(int(data)+5) #can only concatenate str (not "int") to str

jumsu = int(input('점수입력:'))
print(jumsu)
if jumsu >= 90:
    print('우수')
elif jumsu >= 80: #else 담에 나오는 if를 elif로 쓸 수 있다.
        print("보통")
else:
    print('저조')

jum =80
if 90 <= jum <= 100:
    print('A')
elif 70 <= jum <= 90:
    print('B')
else:
    print('C')

print('--------')
names = ['홍길동', '신기해', '이기자']
if '홍길동' in names:
    print('친구 이름이야')
else:
    print('누구야')

if (count := len(names) >=3):
    print(f"인원수가 {count}명 이므로 단체 할인 적용")
else:
    print("ㅠㅠ")

scores = [95,88,76,92,81]
if(avg := sum(scores)/len(scores)) >= 80:
    print(f"우수반 평균 점수 : {avg}")

print()
print('삼항 연산')
a= 'kbs'
b=9 if a=='kbs' else 11
print('b:',b)

a= 11
b= 'mbc' if a ==9 else 'kbs'
print('b:',b)

a=3
print(0 if a<5 else 1 if a<10 else 2)
print("끝")