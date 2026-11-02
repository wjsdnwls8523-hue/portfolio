#회귀분석 문제 3)    
#kaggle.com에서 carseats.csv 파일을 다운 받아 (https://github.com/pykwon 에도 있음) Sales 변수에 영향을 주는 변수들을 선택하여 선형회귀분석을 실시한다.
#변수 선택은 모델.summary() 함수를 활용하여 타당한 변수만 임의적으로 선택한다.
#회귀분석모형의 적절성을 위한 조건도 체크하시오.
#완성된 모델로 Sales를 예측.

#다중선형모델의 적절성 선행 조건 실습 - ols 사용 
#선형성, 정규성, 등분산성, 독립성, 다중공선성 검정을 기본적으로 확인함.

import pandas as pd
import numpy as np
import statsmodels.formula.api as smf
import statsmodels.api
import seaborn as sns
import matplotlib.pyplot as plt 
plt.rc('font', family='AppleGothic')  # 맥 : 'malgun gothic' -> 'AppleGothic'
plt.rcParams['axes.unicode_minus'] = False  # 음수 기호(-) 깨짐 방지

df = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8//Carseats.csv")
print(df.head(3), df.shape)
print(df.info())
df=df.drop([df.columns[6],df.columns[9],df.columns[10]],axis=1) #삭제 : 6,9,10번 컬럼 (수정 : 리스트로 묶어서 전달)
print(df.corr())

lm =smf.ols(formula='Sales ~ Income+Advertising+Price+Age', data=df).fit()
print(lm.summary()) #4대의 독립변수가 모두 p값이 0.05작아 유의한 변수임.
#Skew(왜도 -0이면 좌우 대칭):0.218(대체로 대칭적 분포임)
#Kurtosis(첨도 -3이면 정규분포):2.78(대체로 정규분포임) 
print(f'수정된 결정계수는 {lm.rsquared_adj:.4f} 이므로 양호')

print("\n선형회귀 모델의 적절성 조건 체크 후 모델 사용")
print(df.columns)
#['Sales', 'CompPrice', 'Income', 'Advertising', 'Population', 'Price', 'Age', 'Education']

#잔차항 구하기 
df_lm = df.iloc[:,[0,2,3,5,6]] #Sales, Income, Advertising, Price, Age
print(df_lm.head(2))
fitted = lm.predict(df_lm) #예측값 얻기
residual = df_lm['Sales'] - fitted
print('잔차(residual) :', residual[:5])
print('잔차 평균 :', np.mean(residual)) #-1.0191847366058937e-14 

print('1) 잔차의 정규성 : 잔차가 정규성을 따르는지 확인')
from scipy.stats import shapiro
import statsmodels.api as sm

stat, pv = shapiro(residual)
print(f"통계량 : {stat:.5f}, p값 :{pv:.5f}")
print("정규성 만족" if pv >= 0.05 else '정규성 위배')

#Q-Q plot 
sm.qqplot(residual,line='s')
plt.title('Q-Q plot으로 정규성 확인')
plt.show()

print('2) 선형성 검정')
from statsmodels.stats.diagnostic import linear_reset
reset_result = linear_reset(lm, power=2, use_f=True)
print(f'reset_result :{reset_result.pvalue:.5f}')
print('선형성 만족' if reset_result.pvalue >=0.05 else '선형성 불만족')

#plot
sns.regplot(x=fitted, y=residual, lowess=True, line_kws={'color':'red'})
plt.plot([fitted.min(), fitted.max()], [0,0], '--', color='grey')
plt.show()

print('3) 등분산성 검정')
from statsmodels.stats.diagnostic import het_breuschpagan
# 수정 : 종속변수 Sales가 아니라, 모델에 쓴 독립변수들(Income, Advertising, Price, Age)을 넣어야 함
exog = sm.add_constant(df_lm[['Income', 'Advertising', 'Price', 'Age']])
bp_test = het_breuschpagan(residual, exog)
bp_stat, bp_pvalue = bp_test[0], bp_test[1]
print(f'p-value :{bp_pvalue}')
print('등분산성 만족' if bp_pvalue >=0.05 else '등분산성 불만족')
#시각화는 선형성

print('4) 독립성 검정 : 독립변수들 간에 값이 서로 관련되지 않아야한다.')
#잔차가 자기상관(인접 관측치의 오차가 관련됨)이 있는지 확인 
#Durbin-Watson : 잔차의 자기상관 (autocorrelation) 검정 지표 (model.summary()로 확인 가능)
#값의 범위는 0~4이고 2이면 정상(자기상관 없음). <2이면 양의,  >2이면 음의 자기상관이 있다.

import statsmodels.api as sm 
print('Durbin-Watson :',sm.stats.stattools.durbin_watson(residual))
#Income,Advertising,Price, Age간에 서로 관련이 없다.

#plot
plt.plot(np.arange(len(residual)),residual, marker='o', linestyle='-')
plt.axhline(0, color='red',linestyle='--')
plt.xlabel('잔차')
plt.ylabel('독립성확인 : 잔차순서그래프')
plt.grid(alpha=0.3)
plt.show() #잔차가 0을 중심으로 불규칙하게 움직이므로 독립성에 부합한다.

print('5) 다중공선성 검정 : 독립변수들 간에 강한 상관관계가 있어서는 안된다.')
#VIF(variance_inflation_factor , 분산 인플레 요인, 분산 팽창 지수)
from statsmodels.stats.outliers_influence import variance_inflation_factor
df_ind = df[['Income','Advertising','Price','Age']] #독립변수
vifdf = pd.DataFrame()
vifdf['변수'] = df_ind.columns
vifdf['vif_value'] = [variance_inflation_factor(df_ind.values, i)for i in range(df_ind.shape[1])]
print(vifdf) #10을 초과하지 않으면 다중공선성 문제 없음 
#            변수  vif_value
#0       Income   1.007169
#1  Advertising   1.005814
#2        Price   1.016227
#3          Age   1.010663

#시각화 
sns.barplot(x='변수', y='vif_value', data = vifdf)
plt.axhline(10, color='red', linestyle='--')
plt.title('다중공선성 검정')
plt.ylabel('vif')
plt.show()

print("------")
#유의한 모델이므로 완성된 모델 저장 후 읽어 모델 재사용
#방법1
import joblib

joblib.dump(lm, 'carseat.model')
#이후부터는 아래처럼 읽어 사용하면 됨
mymodel = joblib.load('carseat.model')  # 수정 : 'carseat.moedl' -> 'carseat.model'
print(mymodel.summary())

print('새로운 값으로 예측')
new_df = pd.DataFrame({'Income':[35,62], 'Advertising':[6,3], \
                    'Price':[105,88], 'Age':[32,55]})
new_pred=mymodel.predict(new_df)
print('Sales 예측결과 :', new_pred.values)