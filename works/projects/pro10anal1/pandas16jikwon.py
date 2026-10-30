# 원격 db 연동 : jikwon 자료를 읽어 dataframe에 저장 
import pymysql 
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
#import koreanize_matplotlib
from matplotlib import font_manager, rc
import csv 

# "맑은 고딕" 폰트로 한글 깨짐 방지 (koreanize_matplotlib 대신)
font_name = font_manager.FontProperties(fname="c:/Windows/Fonts/malgun.ttf").get_name()
rc('font', family=font_name)
plt.rcParams['axes.unicode_minus'] = False

config = {
    'host':'127.0.0.1',
    'user':'root',
    'password':'비밀번호',
    'database':'test',
    'port':3305,
    'charset':'utf8'   
}

conn = None
cursor = None

try:
    conn = pymysql.connect(**config)
    cursor = conn.cursor()   

    sql="""
    select jikwonno,jikwonname,busername,jikwonjik,jikwongen,jikwonpay
    from jikwon inner join buser on jikwon.busernum=buser.buserno
    """
    cursor.execute(sql)
    # jikwon 자료 -> DataFrame 방법1 :결과 : dataframe에 저장
    df1 =pd.DataFrame(cursor.fetchall(),
                        columns=['jikwonno','jikwonname','busername','jikwonjik','jikwongen','jikwonpay'])
    print(df1.head(3))
    print('연봉의 총합 :',df1['jikwonpay'].sum()) #연봉의 총합 : 159150

    print("DataFrame의 자료를 csv 파일로 저장")
    cursor.execute(sql)
    #이미 읽은 자료는 dataframe에 한 행씩 처리 완료되어 ram에는 자료 소진됨.
    with open('pandas16.csv',mode='w', encoding='utf-8')as fobj:
        writer = csv.writer(fobj)
        for row in cursor.fetchall():
            writer.writerow(row)

    #csv 파일을 읽어 dataFrame에 저장 
    dfcsv = pd.read_csv('pandas16.csv', header=None, names=['번호','이름','부서','직급','성별','연봉'])
    print(dfcsv.head(3))

    print("\n\n")
    # jikwon 자료 -> DataFrame 방법2 :결과 : dataframe에 저장
    df2 = pd.read_sql(sql, conn) #비공식
    df2.columns = ['번호','이름','부서','직급','성별','연봉']
    print(df2.head(3))
    print()
    print(df2[:3])
    print()
    print(df2[:-27])
    print()
    print('건수 :', df2['이름'].count(),' ',len(df2))
    print('부서별 인원수:',df2['부서'].value_counts())
    print('연봉 7000 이상 :',df2.loc[df2['연봉']>=7000])

    #교차표 출력(성별, 직급별)
    ctab = pd.crosstab(df2['성별'],df2['직급'],margins=True)
    print('교차표:\n', ctab)

    #시각화 
    # 수정: groupby(['직급'],['연봉'].mean()) -> groupby('직급')['연봉'].mean()
    jik_ypay = df2.groupby('직급')['연봉'].mean()  # 직급별 연봉 평균 
    print('jik_ypay:\n', jik_ypay)

    # explode 개수는 직급 종류(카테고리) 개수와 정확히 같아야 함
    # 직급이 5개(예: 사원,대리,과장,차장,부장)가 아니면 아래 튜플 길이도 에러가 남
    # 안전하게 직급 개수에 맞춰 자동으로 만들고 싶으면 아래 주석 라인 사용
    # explode = [0.05] * len(jik_ypay)
    plt.pie(jik_ypay, explode=(0.2,0,0,0.3,0), 
            labels=jik_ypay.index, shadow=True)
    plt.show()
            
except Exception as e:
    print('처리 오류:', e)
finally:
    if cursor: 
        cursor.close()
    if conn:
        conn.close()