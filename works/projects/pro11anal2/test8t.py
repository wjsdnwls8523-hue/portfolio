import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns 
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

# 단일 모집단의 평균에 대한 가설검정(one-sample t test)
# 실습예제1)
# A 중학교 1학년 1반 학생들의 시험결과가 담긴 파일을 읽어 처리(국어점수 평균 검정)
# 귀무 : 학생들의 국어 점수 평균은 80
# 대립 : 학생들의 국어 점수 평균은 80이 아니다.

data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/student.csv")
print(data.head(3))
print(data.describe())
print(data['국어'].mean()) #72.9 
print(len(data)) #20 30행이 넘으면 '중심극한정리'에 의해 정규성을 따른다고 가정 
# 중심극한정리 : 표본의 크기(n)가 충분히 커지면 표본 평균들의 분포가 정규분포에 충분히 가까워진다고 본다.
# 30개가 넘지 않으므로 정규성 검정을 시행한다.
# 수집한 데이터가 정규분포(Normal Distribution)를 따르는지 확인
# 샤피로 - 월크 검정 (Shapiro-Wilk Test)으로 데이터가 정규분포를 가지는 지에 대해 확인
print(stats.shapiro(data['국어'])) #alpha 0.05 > pvalue =0.0129597 정규성 만족 못함.

# 정규성을 만족한 경우는 ttest_1samp() 수행
#정규성을 만족 못한 경우 대안(Wilcoxon test)
from scipy.stats import wilcoxon
wilcoxon_result = wilcoxon(data["국어"] - 80)
print('wilcoxon_result :', wilcoxon_result)
# 해석 : alpha 0.05 < pvalue=0.397776 이므로 귀무가설 채택

# 정규성을 만족한 경우는 ttest_1saml() 수행
ttest_result = stats.ttest_1samp(data['국어'], popmean=80)
print('ttest_result:', ttest_result)
# 해석 : alpha 0.05 < pvalue= 0.1985605 이므로 귀무가설 채택

# 결론 : 정규성은 부족하나 귀무가설 채택이라는 동일 결론을 얻음 
#만약 표본 수가 크다면 그냥 ttest_1samp을 써도 된다.
# 보고서 작성 시에는 "shapiro-wilk 검정 결과 정규성 가정이 다소 위배되었으나
# 비모수검정(wilcoxon) 결과도 동일하므로 ttest_1samp 결과를 신뢰할 수 있다" 라고 명시한다.

print('---------------') 
#실습예제2)
#여아 신생아 몸무게의 평균 검정 수행 babyboom.py
#여아 신생아의 몸무게는 2.8kg으로 알려저 왔으나 이보다 더 크다는 주장
# 표본으로 여아 18을 뽑아 체중을 측정하였다고 할 때 
data2 = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/babyboom.csv")
print(data2.head(3))
pd.set_option("display.max_columns", None)
print(data2.describe())
print()
fdata = data2[data2.gender ==1] #1:여아, 2:남아
print(fdata, ' ', len(fdata)) #18명이 여아 
print("여아 신생아 몸무게 평균 :",np.mean(fdata.weight)) #3132
#평균 2800과 3132는 평균에 차이가 있는가 
print("여아 신생아 몸무게 표준편차:",np.std(fdata.weight))

#one sample t-test
result2 = stats.ttest_1samp(fdata['weight'], popmean=2800)
print("result2:", result2)
# 해석1 (p값 사용) : 유의수준 0.05 > pvalue=0.0392684이므로 귀무 기각 
# 해석2 (t분포표 사용) :
#t rkqt : 2.2331876, df:17, alpha : 0.05, cv(임계값)? 1.740 
# t 값이 cv값 오른쪽에 있으므로 귀무 기각

print("t-test 선행 조건으로 정규성 확인(n < 30)----------")
# 정규성 확인방법1 : shapiro test
print(stats.shapiro(fdata['weight']))
#pvalue=0.0179847 < 0.05 이므로 정규성을 만족하지 못함.

# 정규성 확인방법2 시각화 : histplot
sns.histplot(fdata['weight'],kde=True) #왜곡된 데이터 분포를 확인할 수 있다.
plt.show()

#정규성 확인 방법3 시각화 : Quantile-Quantile plot (Q-Q plot)
stats.probplot(fdata['weight'], plot=plt) #(Q-Q plot)상에서 잔차가 정규성을 만족 못함.
plt.show()

# 정규성 만족 못해 wilcoxon 검정
result3 = wilcoxon(fdata['weight']-2800)
print("result3 :", result3)
# 해석 : pvalue=0.0342330 < 0.05 이므로 기무 기각.
