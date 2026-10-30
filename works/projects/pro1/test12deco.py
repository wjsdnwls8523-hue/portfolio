#함수 장식자(데코레이터, Decorator)는 기존의 함수 코드를 수정하지 않고도 함수의 앞뒤에 새로운 기능을 더해 확장할 수 있게 해주는 
# 파이썬의 강력한 문법 기능 
# @ 기호를 사용하여 함수 위에 붙여서 사용. @- function decorator
#함수 장식자의 주요 특징기능 확장:
#  원래 함수를 바꾸지 않고 로그 남기기, 
# 시간 측정 같은 공통 기능을 더한다.
# 코드 재사용: 같은 장식자를 여러 함수에 반복해서 쓸 수 있다.
# 가독성 증가: 코드가 깔끔해지고 핵심 기능만 남게 된다.
#기본 작동 원리
# : 장식자는 함수를 인자로 받아 내부에서 새로운 함수를 감싸서(wrapper) 반환.

def make2(fn):
    return lambda:"안녕" + fn()

def make1(fn):
    return lambda:"반가워" + fn()

def helloFunc():
    return"홍길동"

hi = make2(make1(helloFunc)) 
print(hi()) #안녕반가워홍길동

@make2
@make1
def helloFunc2():
    return "고길동"
print(helloFunc2())

print('-------')
def traceFunc(func):
    def wrapperFunc(a,b):
        r=func(a,b)
        print(f'함수명:{func.__name__}(a={a}, b={b}, {r})')
        return r
    return wrapperFunc #함수 주소 반환

@traceFunc 
def addFunc(a,b):
    return a+b
print(addFunc(10,20))