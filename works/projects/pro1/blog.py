# default parameter : 입력이 없으면 기본값 사용
def showGugu(start, end=5):
    for dan in range(start, end+1, 1):
        print(str(dan) + '단 출력')
        for i in range(1, 10):
            print(f'{dan}*{i}={dan*i}', end=' ')
        print()

showGugu(2, 3)      # start, end 둘 다 입력
showGugu(2)         # end 생략 -> default parameter(5) 사용

# variadic parameter : argument 개수가 정해지지 않은 경우
def func3(w, h, **other):   # **는 나머지 argument들을 dict로 묶어준다
    print(f'몸무게:{w}, 키:{h}')
    print(f'기타: {other}')

func3(80, 180, irum='신기해', nai=33)
# 몸무게:80, 키:180 / 기타: {'irum': '신기해', 'nai': 33}
# showGugu(start=7, 9)  # SyntaxError: positional argument follows keyword argument

def outer2(tax):          # tax는 outer2의 local variable
    def inner2(su, dan):
        amount = su * dan * tax
        return amount
    return inner2          # function 자체(주소)를 반환 -> 이게 closure

q1 = outer2(0.1)           # tax=0.1을 "기억"하는 function이 만들어짐
print(q1(5, 50000))        # 25000.0

q2 = outer2(0.05)          # tax=0.05를 기억하는 또 다른 function
print(q2(5, 50000))        # 12500.0

# filter로 조건에 맞는 값만 골라내기
print(list(filter(lambda a: a % 5 == 0 or a % 7 == 0, range(1, 101))))

def out():
    count = 0
    def inn():
        nonlocal count   # 이걸 안 쓰면 count를 새로 만들려는 걸로 인식해서 에러남
        count += 1
        return count
    print(inn())

# 방법1 : import 모듈명
import pack1.mymod1
pack1.mymod1.listHap([1,2],[3,4,5])

# 방법2 : from 모듈명 import 멤버
from pack1.mymod1 import kbsFunc
kbsFunc()

# 방법3 : 하위 package까지 지정
import pack1.subpack.sbs
pack1.subpack.sbs.sbsMansae()

if __name__ == '__main__':
    print('와우 내가 메인 모듈이야')   # 직접 실행될 때만 동작



from turtle import *
p = Pen()
p.color('red', 'yellow')
p.begin_fill()
while True:
    p.forward(200)
    p.left(170)
    if abs(p.pos()) < 1:
        break
p.end_fill()


class TestClass:
    aa = 1                     # class variable(멤버) : 모든 object가 공유

    def __init__(self):        # constructor : object 생성 시 1회 자동 호출
        print('constructor 호출 - 초기화 담당')

    def __del__(self):         # destructor : 프로그램/object 종료 시 자동 호출
        print('destructor : 마무리 작업')

    def showMessage(self):     # 일반 method, 첫 argument는 항상 self
        print(self.aa)

test = TestClass()
test.showMessage()          # 1. Bound method call (object.method())
TestClass.showMessage(test) # 2. UnBound method call (class.method(object))


class Car:
    handle = 1              # class variable : 모든 object가 공유

    def __init__(self, name, speed):
        self.name = name    # instance variable : object마다 따로 가짐
        self.speed = speed

    def printHandle(self):
        return self.handle

car1 = Car('tom', 10)
car2 = Car('oscar', 20)
print(car1.__dict__)   # {'name': 'tom', 'speed': 10} - object마다 가진 것만 보임

Car.handle = 2      # 원본 class의 handle을 바꾸면
print(car1.printHandle())   # 2
print(car2.printHandle())   # 2  <- car1, car2 둘 다 바뀐다!

kor = 100   # module(파일 전체)의 멤버 : global variable

def abc():
    print('module의 멤버 function')

class My:
    kor = 80   # My class만의 class variable

    def abc(self):
        print('My class 멤버 method')

    def show(self):
        print(kor)       # 100 (global variable kor)
        print(self.kor)  # 80  (My class의 kor)
        abc()             # module function abc() 호출
        self.abc()        # My class의 method abc() 호출

myObj = My()
myObj.show()


# test22singer.py
class Singer:
    title_song = "아 대한민국"
    def sing(self):
        print("노래는 ", self.title_song)

# test22class.py
from test22singer import Singer   # 외부 파일의 class 가져오기

bts = Singer()
bts.sing()                         # 노래는  아 대한민국
bts.title_song = "Stay for a night"  # bts만의 값으로 덮어쓰기
bts.sing()                         # 노래는  Stay for a night

ive = Singer()
ive.sing()                         # 노래는  아 대한민국 (bts와 별개)

import math
class CalcTest:
    def __init__(self, x1, y1, x2, y2, offset=1.0):
        self.x1, self.y1, self.x2, self.y2 = x1, y1, x2, y2
        self.offset = offset   # log는 0/음수 불가라 offset으로 보정

    def distance(self):        # 두 점 사이 거리(피타고라스 정리)
        dx, dy = self.x2 - self.x1, self.y2 - self.y1
        return math.sqrt(dx**2 + dy**2)

    def slope(self):           # 기울기 = y변화량 / x변화량
        dx, dy = self.x2 - self.x1, self.y2 - self.y1
        return None if dx == 0 else dy / dx

    def transform(self, x_list):   # log 변환 (list comprehension 활용)
        return [math.log(x + self.offset) for x in x_list]



    from test24PohamHandle import PohamHandle


class PohamCar:

    turnShowMessage = '정지'

    def __init__(self, ownerName):
        self.ownerName = ownerName
        self.handle = PohamHandle()   # composition(has-a relationship) : 부품처럼 소유

    def turnHandle(self, q):
        if q > 0:
            self.turnShowMessage = self.handle.rightTurn(q)
        elif q < 0:
            self.turnShowMessage = self.handle.leftTurn(q)
        else:
            self.turnShowMessage = '직진'

tom = PohamCar("전우진")
tom.turnHandle(10)
print(tom.ownerName + "의 회전량은 " + tom.turnShowMessage)


class LottoBall:
    def __init__(self, num):
        self.num = num

class LottoMachine:
    def __init__(self):
        self.ballList = [LottoBall(i) for i in range(1, 46)]  # 1~45번 공 생성

    def selectBalls(self):
        random.shuffle(self.ballList)   # 공 섞기
        return self.ballList[0:6]       # 앞에서 6개만 뽑기

class LottoUI:
    def __init__(self):
        self.machine = LottoMachine()

    def playLotto(self):
        input("로또를 시작하려면 엔터키를 누르세요")
        for ball in self.machine.selectBalls():
            print(ball.num)

if __name__ == '__main__':
    LottoUI().playLotto()