#분산분석 (ANalysis Of Variance)
# : 세 개 이상의 모집단에 대해 가설검정
# : 분산이 발생한 과정을 분석하여 요인에 의한 분산과 요인을 통해 나누어진 각 집단 내의
# 분산으로 나누고 요인에 의한 분산이 의미있는 크기를 가지는지를 검정하는 것을 의미한다
# 세 집단 이상의 평균비교에서는 독립인 두 집단의 평균 비교를 반복하여 
# 실시할 경우에 제 1종 오류가 증가하게 되어 문제가 발생한다
# 이를 해결하기 위해 Fisher가 개발한 분산분석을 이용하게 된다.
# 분산이 발생한 과정을 분석하여 요인에 의한 분산과 요인을 통해 나눠진 각 집단내의
# 분산으로 나누고, 요인에 의한 분산이 의미 있는 크기를 가지는지를 검정한다.

# f값 = 집단간분산 / 집단내분산

#서로 독립인 세 집단의 평균 차이 검정
#실습) 세 가지 교육방법을 적용하여 1개월동안 교육받은 교육생80명을 대상으로 실기시험을 실시.   three_sample.csv'
#독립변수(범주형) : 요인은 한개(교육방법) - 방법의 종류가 3가지 (그룸이 세 개)
#종속변수(연속형) : 실기시험 평균 점수

#귀무(영 가설) : 세 가지 교육방법에 따른 실기시험에 평균 점수에 차이가 없다.
#대립(연구가설) : 세 가지 교육방법에 따른 실기시험에 평균 점수에 차이가 있다.

from scipy import stats
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

from statsmodels.formula.api import ols

data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/three_sample.csv")
print(data.head(3),' ',len(data))
print(data.describe())

#이상치(outlier) 시각화 
import matplotlib.pyplot as plt
#plt.boxplot(data.score)
#plt.show()

#이상치 값과 객수 확인 -IQR 이용 
q1 = data['score'].quantile(0.25)
q3 = data['score'].quantile(0.75)
iqr = q3-q1
#이상치 가준
lower = q1 -1.5 *iqr
upper = q3 +1.5 *iqr
print(f"Q1:{q1},Q3:{q3}, IQR:{iqr}")
print("이상치 하한 값 :", lower)
print("이상치 상한 값 :", upper)
outlier = data[(data['score'] < lower) | (data['score'] > upper)]  # 수정 : 비교식 각각을 괄호로 묶음
print('outlier :', outlier)
print('outlier 갯수 :', len(outlier))

data = data.query("score <= 100")
print(len(data))
print(data.describe())

#교육 방법별 만족 건수 - 교차표 
ctab = pd.crosstab(data['method'],data['survey'])
ctab.index=['방법1','방법2','방법3']
ctab.columns=['만족','불만족']
print(ctab)
# -----------------------------------

print("ANOVA 검정")

import statsmodels.api as sm
lin_model = ols("data['score'] ~ data['method']", data=data).fit() #회귀분석 모델 객체 생성
result = sm.stats.anova_lm(lin_model, typ=1)
print(result)

f_value = result.loc["data['method']","F"]
p_value = result.loc["data['method']", "PR(>F)"]
print('f_value :', f_value)
print('p_value :', p_value)

print("\n교육방법별 평균 점수 :\n")
print(data.groupby('method')['score'].mean())
 

#ANOVA는 각 method별 1:1 평균비교는 알려 주지 않는다.
# 이때 사후분석을 이용하면 어느 그룹과의 편균값이 의미가 있는지 없는지를 알 수 있다.
from statsmodels.stats.multicomp import pairwise_tukeyhsd
tukResult = pairwise_tukeyhsd(endog=data['score'], groups=data['method'])
print(tukResult)
#Multiple Comparison of Means - Tukey HSD, FWER=0.05 
#====================================================
#group1 group2 meandiff p-adj   lower   upper  reject
#----------------------------------------------------
#     1      2   0.9725 0.9702 -8.9458 10.8909  False : 유의미한 차이가 없으면 False
#     1      3   1.4904 0.9363 -8.8183  11.799  False : 유의미한 차이가 없으면 True
#     2      3   0.5179 0.9918 -9.6125 10.6483  False

#tukeyhsd 시각화 
import matplotlib.pyplot as plt
tukResult.plot_simultaneous(xlabel='mean',ylabel='group')
plt.show()