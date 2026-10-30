#정규 표현식 : ...
import re # 정규표현식 지원 모듈 로딩

ss="1234 abc가나다abcABC_1234555실습중78입니다_6'python is fun"
print(ss)
#re.findall(패턴, 대상 문자열)
print(re.findall(r'123',ss)) 
print(re.findall(r'가나',ss)) 
print(re.findall(r'[0-9]+',ss)) 
print(re.findall(r'[0-9]{2}',ss)) 
print(re.findall(r'[0-9]{2,3}',ss)) # r처리를 해줘야 이스케이프 처리가 안됨.

print(re.findall(r'[ab]',ss))
print(re.findall(r'[a-zA-Z]',ss))
print(re.findall(r'[a-zA-Z]+',ss))
print(re.findall(r'[가-힣]+',ss))

print(re.findall(r'\d', ss)) #모든숫자
print(re.findall(r'\d+', ss)) 
print(re.findall(r'\D+', ss)) #\D는 숫자만 빼고 다 나옴

print(re.findall(r'\s',ss)) # 공백, 탭 문자
print(re.findall(r'\s+',ss))
print(re.findall(r'\S+',ss)) #/S 는 공백, 탭 문자 이외의 모든것 