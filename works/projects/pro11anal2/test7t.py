# 집단 간 차이분석: 평균 또는 비율 차이를 분석
# 모집단에서 추출한 표본정보를 이용하여 모집단의 다양한 특성을 과학적으로 추론할 수 있다

# 단일 표본 t 검정
# 정규분포의 포본에 대한 기대값을 조사하는 검정방법이다.
# 예상 평균값과 표본 자료 간에 평균의 차이를 검정
# 독립변수 : 범주형, 종속변수:연속형
# 하나의 집단에 대한 표본 평균이 예측된 평균고 같은지 여부를 확인 

import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

#실습 1 : 어느 남성 집단의 평균 키 검정 
# 귀무 : 해당 집단의 평균 키가 177이다 (모수)
# 대립 : 해당 집단의 평균 키가 177이 아니다 (양측 검정)
# 대립 : 해당 집단의 평균 키가 177보다 크다 (단측 검정)
one_sample =[167.0,182.7,169.7,176.8,180.0]
print(np.array(one_sample).mean()) #175.24안 경우 177.0과 차이가 있는가

#단일표본 t 검정(one-sample- ttest)
#하나의 표본 집단 평균이 특정 기준값 (모집단의 가설평균)과 통계적으로 유의한 차이가 있는지 검정
result= stats.ttest_1samp(one_sample, popmean=177.0) # (데이터, 모수의 평균값)
print(result)
#statistic = -0.58775, pvalue = 0.5882740, df=4, 귀무가설 채택 

print()
result2= stats.ttest_1samp(one_sample, popmean=160.0) 
print(result2)
#statistic = 1.74991675, pvalue = 0.15503128, df=4
#해석 유의수준 0.05 > pvalue 0.026787 귀무가설 기각

sns.displot(one_sample, bins=10, kde=False, color='skyblue', edgecolor='black')
plt.axvline(np.mean(one_sample), color='green', linestyle='-', label='표본 평균')
plt.axvline(177, color='red', linestyle='--', label='가설 평균 177cm')
plt.title("교육생 키 분포")
plt.xlabel("키(cm)")
plt.ylabel("빈도(명)")
plt.legend()
plt.show()
