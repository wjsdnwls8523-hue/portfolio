# 형태소 분석
# 말뭉치 (코퍼스, corpus) 자연어 연구, 언어 분석, 인공지능 학습을 위해 다양한 분야의
# 언어 자료를 컴퓨터가 읽고 처리할 수 있도록 모아 놓은 대규모 텍스트 음성 영상 데이터 집합
# 정의 : 사람이 실제로 쓰고 말한 언어 자료를 수집 정제한 데이터.
# 문법 연구, 번역 시스템, 챗봇 등 다양한 언어 데이터 분석의 기초 자료로 활용.
# 형태소는 의미를 가지는 가장 작은 단위를 말함.

# 토큰이란 컴퓨터가 텍스트를 이해하고 연산할 수 있도록 문장, 단어, 형태소,
# 혹은 글자의 조각처럼 의미를 가진 최소 단위로 쪼갠 결과물을 뜻한다.
# 단어토큰, 형태소 토큰, 문자 토큰 ... 

#영어 토큰화 
import nltk
from nltk.tokenize import word_tokenize

# 최초 실행 시 필요한 데이터 다운로드 
#nltk.download("punkt")
#nltk.download("punkt_tab")

text ="I am studying Python with my friends at room."

#1. 토큰화 
tokens = word_tokenize(text)
print(tokens)
print()

#품사 태깅
pos_tags = nltk.pos_tag(tokens)
print(pos_tags)

print('\n\n한국어 토큰 화---------------')
#pip install JPype1
#대표적인 한글 형태소 분석 라이브러리
from konlpy.tag import Okt, Kkma, Komoran

text = "나는 오늘 아침에 학교에 갔다. 가는 길에 국화가 피어 너무 아름다웠다." 

print('Okt --------')
okt = Okt()
print('형태소 : ', okt.morphs(text))
print('품사 태깅 :', okt.pos(text))
print('품사 태깅(어간 포함):', okt.pos(text, stem=True)) #원형 출력 : 그래요 -> 그렇다
print('명사 추출 :', okt.nouns(text))
# 왜 java를 까는지? : 형태소 분석 라이브러리는 파이썬 코드로 짰기때문 

print('Kkma --------')
Kkma = Kkma()
print('형태소 : ', Kkma.morphs(text))
print('품사 태깅 :', Kkma.pos(text))
print('명사 추출 :', Kkma.nouns(text))

print('Komoran --------')
Komoran = Komoran()
print('형태소 : ', Komoran.morphs(text))
print('품사 태깅 :', Komoran.pos(text))
print('명사 추출 :', Komoran.nouns(text))