#LinearRegression 사용 : mtcars dataset으로 모델 생성 후 평가 점수 출력
from sklearn.linear_model import LinearRegression
import statsmodels.api
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression    # summary() 지원안함
from sklearn.metrics import r2_score, explained_variance_score, mean_squared_error
from sklearn.preprocessing import MinMaxScaler  # 정규화 클래스

mtcars = statsmodels.api.datasets.get_rdataset('mtcars').data
print(mtcars.head(3))
print('상관계수:\n', mtcars.corr(method='pearson'))
print()

#hp가 mpg에 영향을 주는 인과관계가 있다고 가정하고 모델 생성 추진 
x= mtcars[['hp']].values
print(x[:5]) #2차원
y= mtcars['mpg'].values
print(y[:5]) #1차원

lmodel = LinearRegression().fit(X=x, y=y)
print('slope :', lmodel.coef_)
print('intercept :', lmodel.intercept_)

plt.scatter(x,y)
plt.plot(x, lmodel.coef_ * x+ lmodel.intercept_, c='r')
plt.show()

#mpg 예측 
pred = lmodel.predict(x)
print('예측 값 :', np.round(pred[:5],1))
print("실제 값 :", y[:5])

#모델 성능 지표
#MSE(mean squared error) : 모델 내부 비교, 계산 편리(단위가 제곱된 값)
# RMSE(MSE 제곱근) : 보고/해석용으로 많이쓴다, 해석이 편리하다 (원래 단위값 사용) 
print('MSE :', mean_squared_error(y,pred))
print('RMSE :', np.sqrt(mean_squared_error(y,pred)))
print('r2_score(결정계수, 설명력) :',r2_score(y, pred))
# 모델 평가 시 r2_score 하나만 보고 모델 판단 x (이상치에 민감, 변수가 많으면 설명력이 좋아진다)
# 모델 평가는 r2_score, RMSE 등과 함께 적어준다. 

# 모델 저장 및 읽기는 이전 실습과 동일 
print('새로운 hp로 mpg 예측')
new_hp = [[100],[110],[120]]
new_pred = lmodel.predict(new_hp)
print('예측 결과 :', np.round(new_pred.ravel(),2))