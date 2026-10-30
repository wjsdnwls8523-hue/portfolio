# 기본 자료형 : int, float, bool, complex
# 묶음 자료형 : str, list, tuple, set, dict 

# str : 문자열 저장 단위, 순서가 있다, 수정 불가 
s = "sequence"
print("길이(크기):", len(s))
print("포함 횟수:", s.count('e'))
print('검색위치:', s.find('e'), s.find('e',3), s.rfind('e')) # find() : 왼쪽부터 검색, rfind() : 오른쪽부터 검색
print('첫 글자 유무:', s.startswith('s'), s.startswith('a')) # 대소문자 구분

# enter - 13, 0 - 48

print()
ss =  "mbc"
print(ss, id(ss))
ss= "abc"
print(s, id(ss))   #새로운 객체를 만듦, 수정이 되지않음을 말함

print('인덱싱 / 슬라이싱')
print(s[0], s[5], s[-1]) # 인덱싱 : 0부터 시작, -1은 마지막 글자
print(s[0:4], s[:4], s[-4:-1]) # 슬라이싱 : 시작위치:끝위치(끝위치는 포함하지 않음) #sequ sequ enc

print(s[::2], s[0:8:3], s[0:len(s)]) #증가치 적용 

print("*" * 10)
#list : 다양한 종류의 자료 묶음형. 순서0,수정0, 중복0
a = [1,2,3] # [다양한 종류의 데이터, ...]
print(a, a[0], a[0:2])
b= [10,a,10, 20.5, True, '문자열']
print(b)

print()
family = ['엄마', '아빠', '나', '동생']
print(family, id(family))
family.append('남동생') #추가
print(family, id(family)) 
family.remove('나') #삭제
print(family)
family.insert(0, '할머니') #삽입
print(family)
family.extend(['삼촌', '고모', '조카']) #추가
print(family)
family +=['이모',]
print(family)

family.remove('아빠') #값에 의한 삭제
del family[2] #순서에 의한 삭제
print(family)

print()
kbs = ['123','34','234']
kbs.sort() #문자열 정렬
print(kbs)
mbc = [123,34,234]
mbc.sort() # 오름차순 - 리스트 값 순서가 바뀜
print(mbc)
mbc.sort(reverse=True) #숫자 역순 정렬
print(mbc)

sbs = [123,34,234]
ytn = sorted(sbs)
print(ytn)
print(sbs)

print("*" *10)
# tuple : 리스트와 유사. 읽기 전용 - 수정  x
t = (1,2,3,4) #(다양한 종류의 데이터면 튜플)
t= 1,2,3,4 #위와 동일
print(t, type(t))

k=(1,) #주의  
print(k, type(k))

print(t[0], t[1:3])
#t[0] = 9 # 'tuple' object does not support item assignment

# 튜플 값 수정 시 리스트로 형변환 사용 
imsi = list(t) #type 변환
print(type(imsi))
imsi[0]=9
t= tuple(imsi)
print(t, type(t))

print("--" *10)
#set : 순서 x, 중복x, 수정 0
ss = {1,2,3,2}
print(ss, type(ss)) #중복데이터가 제거
ss2={3,4}
print(ss.union(ss2)) #합집합 
print(ss.intersection(ss2)) #교집합 
print(ss -ss2, ss|ss2, ss&ss2) #차, 합, 교집합

ss.update({6,7})
print(ss)
ss.discard(7) #값 삭제
ss.discard(7) #값 삭제 : 해당 값 없으면 통과 
ss.remove(6) #값 삭제
#ss.remove(6) # 값 삭제 : 해당값 없으면 err
print(ss)

print()
li=['aa', 'aa', 'bb', 'cc', 'aa']
print(li)
imsi = set(li)
li = list(imsi)
print(li)

print("--" *10)
#dict: 사전 자료형 {'키':값} 형태
#방법1
mydic = dict(k1=1, k2='ok', k3=1234)
print(mydic, type(mydic))

#방법2
dic = {'파이썬':'뱀', '자바':'커피', '번호':123}
print(dic, type(dic))
print(len(dic))
print(dic['자바']) #키로 값을 검색
print(dic.get('자바'))
#print(dic[0]) # 인덱싱 불가 (순서가 없기때문)

dic['금요일']='wow' #추가
print(dic) 

del dic['번호']
print(dic)

print(dic.keys()) # 딕셔너리의 keys, values는 list로 받는다. 
print(dic.values())

