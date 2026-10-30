# 독립표본 t - 검정 
# 실습 )두 가지 교육 방법에 따른 평균 시험 점수에 대한 검정수행 
#귀무: 두 가지 교육방법에 따른 평균 시험 점수에 차이가 없다
#대립: 두 가지 교육방법에 따른 평균 시험 점수에 차이가 있다
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns 
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/two_sample.csv")
print(data.head(3))
#print(data.isnull().sum())
#print(data['score'].isnull().sum())
#print(data.isnull().any)

# 교육방법(method), 점수(score)만 분리 
ms = data[['method','score']]
m1 = ms[ms['method']== 1] #교육방법1
m2 = ms[ms['method']== 2] #교육방법2
print(m1.head(3))
print(m2.head(3))

# 교육방법에서 score만 별도 기억 
score1 = m1['score']
score2 = m2['score']
print(score1.isnull().sum()) #0
print(score2.isnull().sum()) #2

#NaN 처리 ? 삭제, 0또는 평균으로 대체 
score2 = score2.fillna(score2.mean())

#선행조건 : 두 집단의 정규성 만족여부, 등분산 만족 여부
#정규성 검정
print('score1 정규성 :', stats.shapiro(score1).pvalue) #score1 정규성 : 0.36799117220709787 만족
print('score2 정규성 :', stats.shapiro(score2).pvalue) #score2 정규성 : 0.6714233565616602 만족

#정규성 시각화 
plt.figure(figsize=(10,5))
sns.histplot(score1, kde=True, color='red', alpha=0.5, label='교육방법1')
sns.histplot(score2, kde=True, color='black',alpha=0.5, label='교육방법2')
plt.xlabel('시험점수')
plt.ylabel('빈도')
plt.legend()
plt.show()

# 정규성 시각화 2 :Q-Q plot
fig, ax = plt.subplots(1,2, figsize=(10,5))

# 교육방법 1 
stats.probplot(score1,dist='norm', plot=ax[0]) #dist='norm' : 비교기준은 정규분포 
ax[0].set_title('교육방법1')
ax[0].set_xlabel('이론적 분위수')
ax[0].set_ylabel('표본 분위수')
ax[0].grid()

# 교육방법 2 
stats.probplot(score2,dist='norm', plot=ax[1]) #dist='norm' : 비교기준은 정규분포 
ax[1].set_title('교육방법1')
ax[1].set_xlabel('이론적 분위수')
ax[1].set_ylabel('표본 분위수')
ax[1].grid()
plt.tight_layout()
plt.show()

# 등분산 만족 여부
from scipy.stats import levene
print('등분산 만족 여부 :', levene(score1,score2).pvalue)

result = stats.ttest_ind(score1,score2, equal_var=True)
print('result :', result) #statistic=np.float64(-0.19649386929539883), pvalue=np.float64(0.8450532207209546)
# 해석 : p > 0.05 이므로 귀무가설 채택 
# 두 가지 교육방법에 따른 평균시험 점수에 차이가 없다.