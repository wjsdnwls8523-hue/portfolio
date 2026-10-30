#일원분산분석(one-way ANOVA)으로 그룹 간 평균 차이 검정

# 서초구에 있는 GS 편의점 3개 지역에 근무하는 알바생의 급여에 대한 평균 차이 검정

#귀무: GS 편의점 3개 지역 알바생의 급여에 대한 평균은차이가 없다.
#대립: GS 편의점 3개 지역 알바생의 급여에 대한 평균은차이가 있다

import pandas as pd 
import numpy as np
import scipy.stats as stats
from statsmodels.formula.api import ols 
from statsmodels.stats.anova import anova_lm
import matplotlib.pyplot as plt 
import urllib.request
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

uri = "https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/group3.txt"

# 읽기 1
#data = pd.read_csv(uri, header=None)
#print(data)

# 읽기 2
data = np.genfromtxt(urllib.request.urlopen(uri), delimiter=",")
#print(data)
print(data.shape)

#세 개의 그룹에 월급자료 얻기 - 평균 
gr1 = data[data[:,1] == 1,0]
gr2 = data[data[:,1] == 2,0]
gr3 = data[data[:,1] == 3,0]
print(gr1, ' ',np.mean(gr1))
print(gr2, ' ',np.mean(gr2))
print(gr3, ' ',np.mean(gr3))

print()
#정규성 확인
print(stats.shapiro(gr1).pvalue)
print(stats.shapiro(gr2).pvalue)
print(stats.shapiro(gr3).pvalue)
#정규성을 위반하고 표본도 작다면, 븐포 형태에 의존하지 않는 비모수 검정을 사용
#one-way ANOVA의 대안 - 크루스칼-왈리스 검정
#stats.kruskal(gr1,gr2,gr3)

print()
#등분산성 확인
print(stats.levene(gr1,gr2,gr3).pvalue) #0.04584
print(stats.bartlett(gr1,gr2,gr3).pvalue) #0.35080
#ANOVA에서 등분산성을 만족하지 못한 경우 ---
#WELCH'S ANOVA(웰치 분산분석) : 보편적으로 사용하는 대안
#데이터 변환 : 원래 데이터의 변화하는 방법도 있다.

#일원분산분석 방법1 : anova_lm()
df= pd.DataFrame(data=data, columns=['pay','group'])
#print(df)
lmodel = ols('pay ~ C(group)',data=df).fit()
print(anova_lm(lmodel,type=1))

#해석 : p 0.043589 < alpha 0.05이므로 귀무 기각

#일원분산분석 방법2 : f_oneway()
f_stat, pv = stats.f_oneway(gr1,gr2,gr3)
print('f_stat :',f_stat)
print('p_value :', pv)
#GS 편의점 3개 지역 알바생의 급여에 대한 평균은 차이가 있다. 얼마나 ?

#서초동, 반포동, 양재동 지역 간 평균 차이가 궁금하면 ? 사후검정
from statsmodels.stats.multicomp import pairwise_tukeyhsd
tukResult = pairwise_tukeyhsd(endog=df.pay, groups=df.group)
print(tukResult)

# 시각화
tukResult.plot_simultaneous(xlabel='급여 평균', ylabel='지역')
plt.show()