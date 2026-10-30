#어느 음식점의 매출과 날씨 자료를 이용해 강수 여부에 따른 매출액 평균의 차리 검정 -------------------------
#어느 음식점의 매출 데이터와 기상청이 제공한 날씨 데이터를 활용하여 강수 여부에 따른 매출액의 평균에 차이가 있는지 검정.
#두 집단 : 강수량이 있을 때, 맑을 때
#매출 데이터 : tsales.csv
#날씨 데이터 : tweather.csv
import numpy as np
import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns 
plt.rc('font', family='malgun gothic') #한글깨짐 방지
plt.rcParams['axes.unicode_minus']=False #음수 깨짐 방지

# 귀무 : 강수 여부에 따라 매출액의 평균에 차이가 없다.
# 대립 : 강수 여부에 따라 매출액의 평균에 차이가 있다.
pd.set_option('display.max_columns',None)
sales_data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/tsales.csv", dtype={'YMD':'object'}) #int -> object로 변환해 읽기
print(sales_data.head(2))
print(sales_data.info()) # 328 *
wt_data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/tweather.csv")
print(wt_data.head(2))
print(wt_data.info()) #702 * 9

print()
# sales_data : YMD 20190514, wt_data : tm 2018-06-01 이므로 병합을 위해 변환 
wt_data.tm = wt_data.tm.map(lambda x:x.replace("-", ""))
print(wt_data.head(2))

print()
# 두 데이터 병합
frame = sales_data.merge(wt_data, how='left', left_on='YMD', right_on='tm')
print(frame.columns)

print(frame.head(3), ' ', len(frame))

data = frame.iloc[:, [0,1,7,8]]
print(data.head())
print("결측치 확인 :", data.isnull().sum())

# 독립표본 t 검정 
#print(data['sumRn'] >0) #강수량이 있으면 true

# 칼럼 추가 : rain_yn < ----- 강수량이 있으면 1, 없으면 0을 갖는 컬럼 

#data['rain_yn']= (data['sumRn'] > 0).astype(int) 방법 1
#print(True *1,' ', False *1) 방법 2
data['rain_yn']=(data.loc[:, ('sumRn')] >0) *1 #방법3
print(data.head())
#YMD     AMT  maxTa  sumRn  rain_yn
#0  20190514       0   26.9    0.0        0

sp = np.array(data.iloc[:,[1,4]])
print(sp)

tg1 = sp[sp[:, 1]==0,0]
tg2 = sp[sp[:, 1]==1,0]
print(tg1[:3])
print(tg2[:3])
print('tg1 : 강수 없을 때 매출액 평균 :', np.mean(tg1))
print('tg2 : 강수 있을 때 매출액 평균 :', np.mean(tg2))

plt.boxplot([tg1,tg2], meanline=True, showmeans=True, notch=True)
plt.show()

# 정규성 검정
print(len(tg1),' ',len(tg2))
print(stats.shapiro(tg1).pvalue)
print(stats.shapiro(tg2).pvalue)

#등분산성 검정
print(stats.levene(tg1,tg2).pvalue)

# 독립 표본 t 검정
print(stats.ttest_ind(tg1,tg2,equal_var=True))

