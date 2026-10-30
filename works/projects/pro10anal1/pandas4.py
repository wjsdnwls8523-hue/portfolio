# dataframe 재 구조화 (열을 행으로, 행을 열로 ..)
import numpy as np
import pandas as pd


df = pd.DataFrame(1000 +np.arange(6).reshape(2,3),
        index=['대전','서울'], columns=['2023','2024','2025'])
print(df)

print()
df_row = df.stack() #열을 아래로 내려서 행 인덱스 쪽으로 쌓기
print(df_row)
print()
df_col = df_row.unstack() #행 인덱스를 다시 열 쪽으로 쌓기
print(df_col)

print('\n범주화 --------')
price = [10.3,5.5,7.8,3.6]
cut = [3,7,9,11] # 구간 기준 값
result_cut = pd.cut(price, cut)
print(result_cut)
result_cut = pd.cut(price, bins=cut,labels=['저가','중가','고가'])
print(result_cut)
print(pd.Series(result_cut).value_counts())

print('---')
datas = pd.Series(np.arange(1,1001))
#print(datas)
print(datas[:5])
print(datas.head())
print(datas.head(2))

print(datas[-2:])
print(datas.tail(2)) #상동 

print('\nagg 함수 : 범주의 그룹 별 연산')
datas = pd.DataFrame({
    '부서':['개발','개발','영업','영업','인사','개발'],
    '이름':['길동','철수','영희','민수','유리','찬우'],
    '연봉':[4500,4200,4000,4600,3500,3900],
    '성과점수':[90,85,70,75,88,95]
})
print(datas)
print()
print(datas.groupby('부서')['연봉'].mean())
print(datas.groupby('부서')['연봉'].count())
print(datas.groupby('부서')[['연봉','성과점수']].mean())

pd.set_option('display.max_columns', None)
print(datas.groupby('부서')['연봉'].agg(['sum','mean','count'])) #여러 집계함수

print()
#agg 대신 상요자 함수를 작성

data = pd.DataFrame({
    
    '연봉':[4500,4200,4000,4600,3500,3900],
    '성과점수':[90,85,70,75,88,95]
})


def summaryFunc(gr):
    return{
        'count':gr.count(),
        'mean':gr.mean(),
        'std':gr.std(),
        'min':gr.min(),
    }
print(data.apply(summaryFunc)) #apply : 함수 실행용 함수

print('\nmerge : DataFrame 객체 병합')
df1 = pd.DataFrame({'data1' :range(7), 'key':['b','b','a','c','a','a','b'
]})
print(df1)
df2 = pd.DataFrame({'key':['a','b','d'], 'data2':range(3)})
print(df2)
print()
print(pd.merge(df1,df2, on='key'))#교집합 (inner join)
print()
print(pd.merge(df1,df2, on='key',how='inner'))#교집합 (inner join)
print()
print(pd.merge(df1,df2, on='key',how='outer'))#full outer join
print()
print(pd.merge(df1,df2, on='key',how='left'))#left outer join
print()
print(pd.merge(df1,df2, on='key',how='right'))#right outer join

print()
df3 = pd.DataFrame({'key2':['a','b','d'], 'data2':range(3)})
print(df3)
print(df1)
print(pd.merge(df1,df3, left_on='key',right_on='key2'))

print('---- concat :상하 또는 좌우로 이어 붙이기 ----')
print(pd.concat([df1,df3],axis=0)) #행단위
print()
print(pd.concat([df1,df3],axis=1)) #열단위 

print('\nPIVOT 연산 : pivot과 groupby 명령의 중간적성격')
#pivot : 데이터 열 중에서 두 개의 열을 사용해 데이터의 행열을 재구성
data = {'city':['강남','강북','강남','강북'],
        'year':[2000,2001,2002,2002],
        'pop':[3.3,2.5,3.0,2.0]}
df = pd.DataFrame(data)
print(df)
print(df['pop'].describe())
print()
print(df.pivot_table(index=['city']))
print(df.pivot_table(index=['city'],aggfunc='mean')) #상동
print(df.pivot_table(index=['city','year'],aggfunc=[len,'sum'])) 
print(df.pivot_table(index=['city'],values='pop')) 
print(df.pivot_table(index=['city'],values='pop',aggfunc='mean')) 
print(df.pivot_table(index=['city'],values='pop',aggfunc=len))
print()
#구조 재구성 ==> year:행, city:열, pop:계산값
print(df.pivot_table(index=['year'],values='pop',columns=['city']))
print(df.pivot_table(index=['year'],values='pop',columns=['city'],margins=True))
print(df.pivot_table(index=['year'],values='pop',columns=['city'],margins=True,fill_value=0))

print()
hap = df.groupby(['city'])
print(hap)
print(hap.sum())
print(df.groupby(['city']).sum())
print(df.groupby(['city']).mean())