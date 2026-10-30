#<선호도분석 실습>
# 일원 카이제곱 검정
#5개의 스포츠 음료에 대한 선호도에 차이가 있는지 검정하기 
#귀무 가설 : 스포츠 음료에 대한 선호도에 차이가 없다.
#대립가설 : 스포츠 음료에 대한 선호도에 차이가 있다.

import pandas as pd
import scipy.stats as stats
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv("https://raw.githubusercontent.com/pykwon/python/refs/heads/master/testdata_utf8/drinkdata.csv")
print(data)
print(stats.chisquare(data['관측도수'])) #statistic=20.4881 , pvalue = 0.00039
#판정 : 유의수준: 0.05 > pvalue 0.00039 이므로 귀무 기각 
#스포츠 음료에 대한 선호도 차이가 있다. 라는 의견이 받아들여짐.

exp =[data['관측도수'].sum()/5] *5
print("기대 도수(exp) :", exp)
stat, pv=stats.chisquare(f_obs=data['관측도수'],f_exp=exp)
print(f"검정 통계량(chi2) : {stat:.7f}")
print(f"유의 확률(p) : {pv:.7f}")

# 기대도수
total = data['관측도수'].sum()
expected = [total / len(data)] * len(data)
x = np.arange(len(data))   # 음로 수만큼 x축 좌표
width = 0.35  # 막대 너비

plt.figure(figsize=(10, 5))
plt.bar(x - width / 2, data['관측도수'], width=width, label='관측도수')
plt.bar(x + width / 2, expected, width=width, label='기대도수', alpha=0.6)
plt.xticks(x, data['음료종류'])
plt.xlabel('음료종류')
plt.ylabel('도수')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()