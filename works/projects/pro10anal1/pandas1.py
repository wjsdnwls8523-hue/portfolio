#고수준의 자료구조(series, dataframe)와 빠르고 쉬운 데이터 분석용 함수 제공
#통합된 시계열 연산, 축약 연산, 누락 데이터 처리 ,SQL, 시각화 ... 등을 제공
#데이터 랭글링(DATA Wrangling), 데이터 먼징(data munging)을 효율적으로 처리
#데이터 랭글링과 데이터 먼징은 분석이나 머신러닝에 활용하기 위해 가공되지 않은 원시데이터를 정리 변환 구조화하는 과정을 뜻한다.
import numpy as np
import pandas as pd
from pandas import Series, DataFrame

#Series : 일련의 객체를 담을 수 있는 1차원 배열과 같은 자료구조로 색인(index)을 갖는다.
obj = pd.Series([3,7,-5,4,'일'])
print(obj,type(obj))

print()
obj2 = pd.Series([3,7,-5,4], index = ['a','b','c','d'])
print(obj2)
print(obj2.sum(),' ',np.sum(obj2),' ',sum(obj2))
print(obj2.std())

print(obj2.index) #색인만 출력
print(obj2.values) #값만 출력

#인덱싱 / 슬라이싱 
print(obj2['a']) #'a'인덱스 값 :3
print(obj2[['a']]) # a  3

print(obj2[['a','b']]) # a 3  b 7
print(obj2['a':'c']) # a  3

print()
#print(obj2[2]) #KeyError(key) from err KeyError: 2
print(obj2.iloc[2]) #iloc[위치번호] - series의 2번째 위치에 있는 값 
print(obj2.loc['c']) #loc['인덱스이름']

print()
print(obj2[1:3])
print(obj2.iloc[[2,1]])
print(obj2.iloc[[1,2]])

print()
print('a' in obj2) # 인덱스에 'a'여부 확인 
print('k' in obj2) # 인덱스에 'k'여부 확인

print('\n파이썬 dict 자료를 series 객체로 생성')
names = {'mouse':5000, 'keyboard':35000,'monitor':550000}

obj3= Series(names)
print(obj3, type(obj3))

obj3.index = ['마우스','키보드','모니터']
print(obj3, type(obj3)) #마우스 5000 ...

obj3.name = '상품가격'
print(obj3)

print('------------')
#DataFrame :
df = pd.DataFrame(obj3)
print(df, type(df)) #class 'pandas.DataFrame'
print()

data = {
    'irum':['홍길동','한국인','신기해','공기밥','한가해'],
    'juso':['역삼동','신당동','역삼동','역삼동','신사동'],
    'nai':[23,25,33,30,35],
}
frame = pd.DataFrame(data)
print(frame)

print()
print(frame['irum'], type(frame['irum'])) #class 'pandas.Series'
print(frame.irum, type(frame['irum']))

print(DataFrame(data=data, columns=['juso','irum','nai'])) #열 순서 변경 

#NaN (Not a number, 결측치, 값이 없거나 알 수 없는 이상값)
frame2 = pd.DataFrame(data, 
            columns=['irum','nai','juso','tel'],index=['a','b','c','d','e'])
print(frame2)

frame2['tel'] = '111-1111'
print(frame2)
val = pd.Series(['222-2222','333-3333','444-4444'], index=['b','c','e'])
print(val)

print()
frame2['tel'] = val #기존 자료 덮어쓰기 
print(frame2)

print()
print(frame.T) #전치

print()
print(frame2.values, type(frame2.values)) # 데이터 값 다 뽑아내옴 <class 'numpy.ndarray'>
print(frame2.values[0,1])
print(frame2.values[0:2])

print()
frame3 = frame2.drop('d')
print(frame3)

frame4 = frame2.drop('tel', axis=1)
print(frame4)

print('-------------')
print(frame2)
print(frame2.sort_index(axis=0, ascending=False)) #행 단위 정렬
print(frame2.sort_index(axis=1, ascending=True)) #행 단위 정렬
print()
print(frame2.rank(axis=0)) #순위 매기기
